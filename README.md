# OpenCode Dev Container

A lightweight, cross-platform development container for running the
OpenCode CLI inside your `job_search` repository.

The repository is mounted into the container, so your files and Git
changes remain in the same cloned repository on your computer. The setup
does not depend on the folder path where you clone the repository.

## What you need

Install these on your computer:

-   [Docker Desktop](https://www.docker.com/products/docker-desktop/)
    (or a compatible Docker Engine on Linux)
-   [Visual Studio Code](https://code.visualstudio.com/)
-   The **Dev Containers** extension in VS Code

For the optional rebuild scripts, also install: - Node.js/npm (so `npx`
can run the Dev Container CLI if it is not already installed) - Python 3
for the Python script

## First-time setup

1.  Clone this repository:

    ``` bash
    git clone <REPOSITORY_URL>
    ```

    Replace `<REPOSITORY_URL>` with the Git URL you were given.

2.  Open the cloned `job_search` folder in VS Code.

3.  Make sure Docker Desktop is running.

4.  In VS Code, open the Command Palette:

    -   macOS: `Cmd + Shift + P`
    -   Windows/Linux: `Ctrl + Shift + P`

5.  Run **Dev Containers: Rebuild and Reopen in Container**.

    VS Code will build the container and open the repository inside it.
    The first build may take a few minutes.

6.  Open a terminal in VS Code and run:

    ``` bash
    opencode
    ```

## Rebuilding the container

If you need to recreate the container, use VS Code's Command Palette and
select:

**Dev Containers: Rebuild and Reopen in Container**

Alternatively, run the provided helper script from the repository root.

### macOS / Linux

``` bash
bash .devcontainer/rebuild-opencode.sh
```

### Windows

``` powershell
py .devcontainer\rebuild-opencode.py
```

If the `py` command is unavailable, try:

``` powershell
python .devcontainer\rebuild-opencode.py
```

The script checks that Docker is available and uses the Dev Container
CLI. If the CLI is not installed, it can use `npx` (Node.js/npm must be
installed).

## Repository and file changes

The local repository folder is mounted into the container at:

``` text
/workspace
```

For example, if you cloned the repository to a folder in your home
directory, the container uses that same folder. The configuration uses
`${localWorkspaceFolder}`, so you do not need to edit the mount path for
your computer.

Git operations and file edits made in `/workspace` apply to your cloned
repository.

## Persistent OpenCode data

OpenCode configuration and data are stored in Docker named volumes so
they can persist when the container is recreated. Rebuilding the
container does not normally remove these volumes.

## Troubleshooting

### Docker is not running

Start Docker Desktop, wait until it is ready, then rebuild/reopen the
container.

### `opencode` permission error

If OpenCode reports a permission error under `/home/vscode/.local` or
`/home/vscode/.config/opencode`, a previously created Docker volume may
contain files owned by another user.

Open a terminal in the container and, if `sudo` is available, run:

``` bash
sudo chown -R vscode:vscode /home/vscode/.local /home/vscode/.config/opencode
```

Then try `opencode` again.

### Container does not rebuild

In VS Code, run **Dev Containers: Rebuild and Reopen in Container**
again. Confirm you opened the repository root (the folder containing
`.devcontainer`), not just the `.devcontainer` subfolder.

## Notes

-   Do not add a machine-specific absolute path to `workspaceMount`.
-   Keep `.devcontainer` in the repository so clients receive the same
    configuration when they clone it.
-   The first build requires an internet connection to download the base
    image and install OpenCode.
