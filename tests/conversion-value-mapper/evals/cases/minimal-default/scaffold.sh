#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold`. Copies only the minimal files into the temporary workspace, so the agent
# never gets a path into this repository, where expected.md and the graders sit next to the inputs.
# Not verified: that the harness runs this script with its own location reachable via $0 and the workspace
# as the current directory. If not, write the files here with heredocs instead.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src/google-ads-conversion-actions.csv" input/
cp "$src/google-campaigns.csv" input/
cp "$src/google-shopping-items.csv" input/
cp "$src/product-costs-and-map.csv" input/
