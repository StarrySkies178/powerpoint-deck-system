#!/bin/bash
# render.sh A|B : candidate.pptx -> render.png (96 dpi) and side.png next to original.png
set -e
cd "$(dirname "$0")/$1"
soffice -env:UserInstallation=file:///tmp/lo_mimic_H01$1 --headless --convert-to pdf --outdir /tmp/h01$1 candidate.pptx >/dev/null 2>&1
pdftoppm -r 96 -png -singlefile /tmp/h01$1/candidate.pdf render
