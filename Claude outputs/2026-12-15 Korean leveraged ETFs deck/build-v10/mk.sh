set -e
cd /home/claude/b7; node build.js 2>&1 | tail -5; python3 post.py stage1.pptx deck.pptx; soffice --headless --convert-to pdf deck.pptx >/dev/null 2>&1; rm -rf r; mkdir r; pdftoppm -r ${1:-110} -png deck.pdf r/p; ls -la deck.pptx | awk '{print $5}'
