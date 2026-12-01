#!/usr/bin/env python3
"""Cross-platform rebuild helper for the OpenCode Dev Container."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(command: list[str], *, cwd: Path | None = None) -> int:
    """Run a command and return its exit code, showing output in the terminal."""
    try:
        completed = subprocess.run(command, cwd=cwd, check=False)
        return completed.returncode
    except FileNotFoundError:
        return 127


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    workspace_dir = script_dir.parent

    print()
    print("=" * 38)
    print("      OpenCode Dev Container")
    print("=" * 38)
    print(f"Repository: {workspace_dir}")
    print()

    docker = shutil.which("docker")
    if not docker:
        print("ERROR: Docker CLI was not found.")
        print("Install and start Docker Desktop, then run this script again.")
        return 1

    if run([docker, "info"]) != 0:
        print("ERROR: Docker is not running or is not ready.")
        print("Start Docker Desktop and wait until it is ready.")
        return 1

    devcontainer = shutil.which("devcontainer")
    if devcontainer:
        command = [devcontainer]
    else:
        # npx is included with Node.js/npm. On Windows, shutil.which may
        # return npx.cmd; shell=True is needed for Windows command shims.
        npx = shutil.which("npx") or shutil.which("npx.cmd")
        if not npx:
            print("ERROR: Dev Container CLI and npx were not found.")
            print("Install Node.js (includes npm/npx), or install the Dev Container CLI.")
            return 1
        command = [npx, "--yes", "@devcontainers/cli"]

    command += [
        "up",
        "--workspace-folder",
        str(workspace_dir),
        "--remove-existing-container",
    ]

    print("Rebuilding the container. This may take several minutes...")
    if os.name == "nt" and command[0].lower().endswith((".cmd", ".bat")):
        command_line = subprocess.list2cmdline(command)
        result = subprocess.run(command_line, cwd=workspace_dir, shell=True, check=False)
        code = result.returncode
    else:
        code = run(command, cwd=workspace_dir)

    if code != 0:
        print(f"\nContainer rebuild failed (exit code {code}).")
        return code

    print()
    print("Container rebuild completed.")
    print("Open this repository in VS Code and run:")
    print("  Dev Containers: Reopen in Container")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
