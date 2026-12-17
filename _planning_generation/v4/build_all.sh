#!/usr/bin/env bash
# Rebuild baseline v4: compute once, then write documents, workbooks and diagrams in parallel, then validate.
# Needs python3 (openpyxl, numpy, Pillow, python-docx), google-chrome and LibreOffice. Use --force to recompute an unchanged plan.
set -euo pipefail
cd "$(dirname "$0")"
python3 plan.py "$@" | head -1
printf '%s\n' "sheets.py && bash recalc.sh" "docs.py" "charts.py gantt" "charts.py roadmap" "maps.py executive" "maps.py technical" \
  "maps.py A B" "maps.py C D" "maps.py E F" "maps.py G H" "maps.py I J" | xargs -P 6 -I{} sh -c 'python3 {}'
python3 validate.py
