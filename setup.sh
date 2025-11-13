#! /bin/bash

# 1) Example launch (simplest):
# bash setup.sh

# -----------------------------------------------------------------------------
# Python venv setup with uv

# install uv (if not already installed)
command -v uv &> /dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
# create a .venv local virtual environment (if it doesn't exist)
[ -d ".venv" ] || uv venv

# Determine which PyTorch variant to install based on platform
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux: use CUDA (GPU) variant
    PLATFORM="gpu"
    echo "Detected Linux platform - using CUDA (GPU) PyTorch variant"
elif [[ "$OSTYPE" == "darwin"* ]] && [[ $(uname -m) == "arm64" ]]; then
    # macOS ARM64: use CPU variant
    PLATFORM="cpu"
    echo "Detected macOS ARM64 platform - using CPU PyTorch variant"
else
    # Default to CPU for other platforms
    PLATFORM="cpu"
    echo "Detected other platform - using CPU PyTorch variant"
fi

# install the repo dependencies
uv sync --extra $PLATFORM

# activate venv so that `python` uses the project's venv instead of system python
source .venv/bin/activate


# Install Rust / Cargo
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"