===================
Notebook Extensions
===================

Installation
============

Install nbdime as described in :doc:`installing` in the environment where
you run JupyterLab. The package installs and enables the server extension
and the prebuilt JupyterLab extension. Check their status with the Jupyter
commands for that environment.

.. code-block:: bash

    jupyter server extension list
    jupyter labextension list

Look for ``nbdime`` in the server list and ``nbdime-jupyterlab`` in the
JupyterLab list. If an installed extension is disabled, enable it in the
active environment.

.. code-block:: bash

    jupyter server extension enable nbdime --sys-prefix
    jupyter labextension enable nbdime-jupyterlab --level=sys_prefix

Classic Notebook 6
------------------

The classic Notebook 6 server extension requires Jupyter Server 1
(``jupyter-server<2``). Use the classic extension commands to register
it manually in that environment.

.. code-block:: bash

    jupyter serverextension enable --py nbdime --sys-prefix
    jupyter nbextension install --py nbdime --sys-prefix
    jupyter nbextension enable --py nbdime --sys-prefix


Usage
=====

After installing the classic Notebook extension, one or two buttons should
appear in the notebook toolbar.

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

Disable the JupyterLab and server extensions in the active environment.

.. code-block:: bash

    jupyter labextension disable nbdime-jupyterlab --level=sys_prefix
    jupyter server extension disable nbdime --sys-prefix

For Notebook 6, use the classic extension commands.

.. code-block:: bash

    jupyter serverextension disable --py nbdime --sys-prefix
    jupyter nbextension disable --py nbdime --sys-prefix
    jupyter nbextension uninstall --py nbdime --sys-prefix

Uninstall the nbdime Python package from that environment to remove the
remaining extension files.

If your extension install/configuration gets messed up, run::

    jupyter --paths

And search the folders under the "config" and "data" headers for traces
of nbdime. The configuration might be located in separate nbdime.json files,
and/or have specific entries in other config files.
