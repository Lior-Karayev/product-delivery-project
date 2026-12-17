#!/usr/bin/env bash
# Store calculated values next to the formulas, so that previews and Excel's Protected View show numbers.
set -euo pipefail
out="$(cd "$(dirname "$0")/../../planning_baseline_v4" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
soffice -env:UserInstallation="file://$tmp/profile" --headless --convert-to xlsx --outdir "$tmp/x" "$out/03_Backlog_v4.xlsx" "$out/03_Backlog_Detailed_v4.xlsx" >/dev/null 2>&1
cp "$tmp"/x/*.xlsx "$out/"
