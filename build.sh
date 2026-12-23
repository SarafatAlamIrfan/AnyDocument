#!/bin/bash
# Rebuilds index.html from the modules in src/
cd "$(dirname "$0")"
{ cat src/head.html src/frame.html; echo '<script>'; for f in core kit engine rich docmodel docxio docedit pdfcrypt pdf sheet xlsxio sheeted slides slidedraw slideedit ebook mail code imgedit fixed app; do cat "src/$f.js"; echo; done; echo '</script>'; echo '</body></html>'; } > index.html
echo "Built index.html ($(wc -c < index.html) bytes)"
