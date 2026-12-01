FROM mcr.microsoft.com/devcontainers/base:ubuntu-22.04

# Install OpenCode CLI
RUN mkdir -p /tmp/opencode /opt/opencode && \
    curl -fsSL -o /tmp/opencode/install.sh https://opencode.ai/v2/install && \
    HOME=/opt/opencode bash /tmp/opencode/install.sh --no-modify-path && \
    ln -s /opt/opencode/.opencode/bin/opencode /usr/local/bin/opencode && \
    rm -rf /tmp/opencode

# Prepare persistent OpenCode directories
RUN mkdir -p \
    /home/vscode/.local/state \
    /home/vscode/.local/share/opencode \
    /home/vscode/.config/opencode && \
    chown -R vscode:vscode \
    /home/vscode/.local \
    /home/vscode/.config/opencode
