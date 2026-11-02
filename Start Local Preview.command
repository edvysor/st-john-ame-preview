#!/bin/zsh
# Local-only preview: visit via HTTP to supply a page origin for YouTube iframe.
cd -- "$(dirname -- "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required to preview this local website."
  echo "Install Python 3, or run the site through another local HTTP server."
  echo "See README.md for instructions."
  read "?Press Return to close. "
  exit 1
fi
python3 preview_site.py
