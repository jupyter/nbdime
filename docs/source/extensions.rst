===================
Notebook Extensions
===================

Installation
============

Install nbdime in the same environment as JupyterLab, as described in
:doc:`installing`. That install enables the server extension and
installs the prebuilt JupyterLab extension. Check both from that
environment::

    jupyter server extension list
    jupyter labextension list

``nbdime`` should be listed as enabled under the environment's config
directory, and ``nbdime-jupyterlab`` should be listed as enabled.

``nbdime extensions --enable`` is not that install step. It still calls
``jupyter serverextension``, ``jupyter nbextension``, and
``jupyter labextension install``. On current Jupyter the first two
commands are missing, and ``jupyter labextension install`` is
deprecated and does not enable this prebuilt extension.

If either extension is disabled, enable it again with::

    jupyter server extension enable nbdime --sys-prefix
    jupyter labextension enable nbdime-jupyterlab
    jupyter labextension unlock nbdime-jupyterlab

``--sys-prefix`` writes the server extension config into the active
environment. Disabling the JupyterLab extension also locks it, so
enabling it again includes ``unlock``.


Usage
=====

After installing the extensions, one or two buttons should show up in the
notebook toolbar, as shown in the figure below.

.. figure:: images/nbext-preview.png
   :alt: nbdime buttons in notebook extension

   Figure: nbdime's buttons in the notebook extension.

Clicking the git button will open a new tab showing the diff between
the last commit and the *currently saved* version of the notebook. Note that
this button will only be visible if the notebook is currently in a git
repository.

Clicking the checkpoint button will similarly show the diff between the
*checkpointed* and *currently saved* versions of the notebook.


Removal
=======

To disable the extensions in the active environment, run::

    jupyter server extension disable nbdime --sys-prefix
    jupyter labextension disable nbdime-jupyterlab

``nbdime extensions --disable`` still calls ``jupyter serverextension``,
``jupyter nbextension``, and ``jupyter labextension uninstall``. Those
commands are missing or cannot uninstall this prebuilt extension.

To turn the extensions back on, use the enable commands in the
installation section. Uninstalling the nbdime package removes the
extension files.

If your extension install/configuration gets messed up, run::

    jupyter --paths

And search the folders under the "config" and "data" headers for traces
of nbdime. The configuration might be located in separate nbdime.json files,
and/or have specific entries in other config files.
