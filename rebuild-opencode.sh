#!/usr/bin/env bash
set -euo pipefail

# Rebuild the OpenCode Dev Container for the repository containing this script.
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"

echo
echo "======================================"
echo "      OpenCode Dev Container"
echo "======================================"
echo "Repository: $WORKSPACE_DIR"
echo

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: Docker CLI was not found."
  echo "Please install and start Docker Desktop, then run this script again."
  exit 1
fi

if ! docker info >/dev/null 2>&1; then
  echo "ERROR: Docker is not running."
  echo "Please start Docker Desktop and wait until it is ready."
  exit 1
fi

if command -v devcontainer >/dev/null 2>&1; then
  DEVCONTAINER=(devcontainer)
elif command -v npx >/dev/null 2>&1; then
  echo "Dev Container CLI not found; using npx to run it."
  DEVCONTAINER=(npx --yes @devcontainers/cli)
else
  echo "ERROR: Dev Container CLI and npx were not found."
  echo "Install Node.js (which includes npm/npx), or install the Dev Container CLI."
  exit 1
fi

echo "Rebuilding the container. This may take several minutes..."
"${DEVCONTAINER[@]}" up \
  --workspace-folder "$WORKSPACE_DIR" \
  --remove-existing-container

echo
echo "Container rebuild completed."
echo "Open this repository in VS Code and run:"
echo "  Dev Containers: Reopen in Container"
echo
