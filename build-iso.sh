#!/bin/sh
set -eu

cd "$(dirname "$0")"

if [ "$(id -u)" -ne 0 ]; then
    echo "Run this script with: sudo ./build-iso.sh"
    exit 1
fi

lb build
