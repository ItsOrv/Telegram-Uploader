#!/bin/bash
set -e

echo "Installing Telegram Uploader Bot..."

if ! command -v python3 &>/dev/null; then
