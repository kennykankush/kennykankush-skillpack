#!/usr/bin/env bash
# Verify Quarto is installed on PATH or at ~/.local/share/quarto/bin/quarto. Install if missing.
# Idempotent — safe to run on every research invocation across macOS and Linux.

set -euo pipefail

QUARTO_DIR="$HOME/.local/share/quarto"
QUARTO_BIN="$QUARTO_DIR/bin/quarto"
QUARTO_VERSION="${QUARTO_VERSION:-1.9.37}"

if [ -x "$QUARTO_BIN" ] || command -v quarto >/dev/null 2>&1; then
  exit 0
fi

OS="$(uname -s)"
ARCH="$(uname -m)"

case "$OS" in
  Darwin)
    PLATFORM="macos"
    ;;
  Linux)
    case "$ARCH" in
      x86_64|amd64) PLATFORM="linux-amd64" ;;
      aarch64|arm64) PLATFORM="linux-arm64" ;;
      *)
        echo "Unsupported Linux architecture for auto-install: $ARCH. Install Quarto manually." >&2
        exit 1
        ;;
    esac
    ;;
  *)
    echo "Unsupported OS for auto-install: $OS. Install Quarto manually from https://quarto.org." >&2
    exit 1
    ;;
esac

echo "Quarto not found. Installing v${QUARTO_VERSION} (${PLATFORM}) to $QUARTO_DIR..."
mkdir -p "$QUARTO_DIR"

TMP_TGZ="$(mktemp -t quarto-XXXX.tar.gz)"
trap 'rm -f "$TMP_TGZ"' EXIT

curl -fsSL \
  "https://github.com/quarto-dev/quarto-cli/releases/download/v${QUARTO_VERSION}/quarto-${QUARTO_VERSION}-${PLATFORM}.tar.gz" \
  -o "$TMP_TGZ"

tar -xzf "$TMP_TGZ" -C "$QUARTO_DIR" --strip-components=1

if [ -x "$QUARTO_BIN" ]; then
  echo "Quarto installed: $($QUARTO_BIN --version)"
else
  echo "Quarto install failed — binary not found at $QUARTO_BIN" >&2
  exit 1
fi
