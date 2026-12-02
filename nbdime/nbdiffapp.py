# coding: utf-8

# Copyright (c) IPython Development Team.
# Distributed under the terms of the Modified BSD License.

import argparse
from copy import copy
import json
import os
import sys

from .args import (
    add_generic_args, add_diff_args, process_diff_flags, resolve_diff_args,
    add_diff_cli_args, add_prettyprint_args, ConfigBackedParser,
    prettyprint_config_from_args,
    Path,
    )
from .diffing.notebooks import diff_notebooks
from .gitfiles import changed_notebooks, is_gitref
from .prettyprint import pretty_print_notebook_diff
from .utils import EXPLICIT_MISSING_FILE, read_notebook, setup_std_streams


_description = "Compute the difference between two Jupyter notebooks."


def main_diff(args):
    """Main handler of diff CLI"""
    output = getattr(args, 'out', None)
    process_diff_flags(args)
    base, remote, paths = resolve_diff_args(args)

    # Check if base/remote are gitrefs:
    if is_gitref(base) and is_gitref(remote):
        # We are asked to do a diff of git revisions:
        status = 0
        for fbase, fremote in changed_notebooks(base, remote, paths):
            status = _handle_diff(fbase, fremote, output, args)
            if status != 0:
                # Short-circuit on error in diff handling
                return status
        return status
    else:  # Not gitrefs:
        return _handle_diff(base, remote, output, args)


def _trim_source_trailing_space(notebook):
    """Copy cell sources for terminal display with trailing whitespace normalized."""
    display = copy(notebook)
    display.cells = []
    for cell in notebook.cells:
        cell = copy(cell)
        lines = []
        for line in cell.source.splitlines(keepends=True):
            body = line.rstrip("\r\n")
            ending = line[len(body):]
            trimmed = body.rstrip(" \t")
            if not trimmed and not ending:
                # An unterminated blank line needs one character to stay present.
                trimmed = " "
            lines.append(trimmed + ending)
        cell.source = "".join(lines)
        display.cells.append(cell)
    return display


def _handle_diff(base, remote, output, args):
    """Handles diffs of files, either as filenames or file-like objects"""
    # Check that if args are filenames they either exist, or are
    # explicitly marked as missing (added/removed):
    for fn in (base, remote):
        if (isinstance(fn, str) and not os.path.exists(fn) and
                fn != EXPLICIT_MISSING_FILE):
            print("Missing file {}".format(fn))
            return 1
    # Both files cannot be missing
    assert not (base == EXPLICIT_MISSING_FILE and remote == EXPLICIT_MISSING_FILE), (
        'cannot diff %r against %r' % (base, remote))

    # Perform actual work:
    a = read_notebook(base, on_null='empty')
    b = read_notebook(remote, on_null='empty')

    if not output and getattr(args, 'ignore_trailing_space', False):
        a = _trim_source_trailing_space(a)
        b = _trim_source_trailing_space(b)

    d = diff_notebooks(a, b)

    # Output as JSON to file, or print to stdout:
    if output:
        with open(output, "w") as df:
            # Compact version:
            #json.dump(d, df)
            # Verbose version:
            json.dump(d, df, indent=2, separators=(",", ": "))
    else:
        # This printer is to keep the unit tests passing,
        # some tests capture output with capsys which doesn't
        # pick up on sys.stdout.write()
        class Printer:
            def write(self, text):
                print(text, end="")
        # This sets up what to ignore:
        config = prettyprint_config_from_args(args, out=Printer())
        # Separate out filenames:
        base_name = base if isinstance(base, str) else base.name
        remote_name = remote if isinstance(remote, str) else remote.name
        pretty_print_notebook_diff(base_name, remote_name, a, d, config)

    return 0


def _build_arg_parser(prog=None):
    """Creates an argument parser for the nbdiff command."""
    parser = ConfigBackedParser(
        description=_description,
        prog=prog,
        )
    add_generic_args(parser)
    add_diff_args(parser)
    add_diff_cli_args(parser)
    add_prettyprint_args(parser)

    parser.add_argument(
        "base", help="the base notebook filename OR base git-revision.",
        type=Path,
        nargs='?', default='HEAD',
    )
    parser.add_argument(
        "remote", help="the remote modified notebook filename OR remote git-revision.",
        type=Path,
        nargs='?', default=None,
    )
    parser.add_argument(
        "paths", help="filter diffs for git-revisions based on path",
        type=Path,
        nargs='*', default=None,
    )

    parser.add_argument(
        '--out',
        type=Path,
        default=None,
        help="if supplied, the diff is written to this file. "
             "Otherwise it is printed to the terminal.")

    parser.add_argument(
        '-Z', '--ignore-trailing-space',
        action=argparse.BooleanOptionalAction,
        default=False,
        help="ignore trailing spaces and tabs in cell sources in terminal output.",
    )

    return parser


def main(args=None):
    if args is None:
        args = sys.argv[1:]
    setup_std_streams()
    arguments = _build_arg_parser().parse_args(args)
    return main_diff(arguments)


if __name__ == "__main__":
    sys.exit(main())
