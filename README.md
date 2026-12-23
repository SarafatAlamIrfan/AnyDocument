# AnyDocument

**Open, edit and convert almost any document, right in your browser.**

AnyDocument is a single-page web app that reads 130+ file types and lets you edit them and save to the format you need. Everything runs locally in your browser tab; your files are never uploaded.

![AnyDocument home screen: open files, start a new document and see supported formats](docs/screenshot.png)

## Use it

**Live app: https://anydocument.vercel.app/**

Or open `index.html` in any modern browser (Chrome, Edge, Brave, Firefox, Safari).

An internet connection is needed the first time each kind of file is opened, to load the reader libraries from the jsDelivr CDN.

## What it handles

| Family | Formats | What you can do |
|---|---|---|
| Word processing | DOCX, DOC, DOCM, DOTX, DOT, ODT, OTT, FODT, RTF, WPD, WPS, HWP, HWPX, WRI, ABW | Word processor with styles, themes, headers and footers, columns, sections, tables with formulas, pictures, shapes, charts, equations, footnotes, citations, index, table of contents, tracked changes, comments, compare, mail merge, real print pages, read aloud, dictation |
| PDF | PDF (incl. PDF/A, PDF/X) | View, search, bookmarks; change existing text; highlight, notes, stamps, shapes, links, signatures; fill and create forms; redact; watermark, page numbers, crop; password protection (AES-256) and unlocking with the password; rotate, reorder, merge, split, extract, compress; undo |
| Spreadsheets | XLSX, XLS, XLSM, XLSB, XLTX, XLT, ODS, FODS, Numbers, CSV, TSV, DIF, SYLK | Grid editor with 350+ functions (including XLOOKUP, LET, LAMBDA and spilled arrays), cell styles, conditional formatting, data validation, tables, pivot tables, charts, sparklines, sort, filter, goal seek, protection, undo |
| Presentations | PPTX, PPT, PPTM, PPSX, PPS, POTX, POT, ODP, FODP | Slide editor with themes, layouts, shapes, tables, charts, equations, diagrams, transitions, animations, sections, comments, notes, slideshow and presenter view |
| eBooks | EPUB, MOBI, AZW, AZW3, PRC, PDB, FB2, FBZ, CBZ | Reader with contents, themes, typography, search, bookmarks, highlights and notes; edit text, sections, title and author |
| Web, data & email | HTML, XHTML, MHT, XML, SVG, JSON, JSONL, YAML, EML, MSG, VCF, ICS | Code editor with live preview, tree views, validation, format conversion; email viewer and composer |
| Text & markup | TXT, MD, TEX, LOG, ASC, RST, AsciiDoc, INI, TOML, 30+ code languages | Syntax-highlighted editor, Markdown and LaTeX live preview, log filtering, encoding switch |
| Fixed layout & DTP | XPS, OXPS, PS, EPS, Scribus SLA, IDML | XPS rendering, PostScript source and preview, Scribus pages as editable frames |
| Pictures | PNG, JPG, WebP, GIF, BMP, SVG | Image editor: crop, resize, rotate, adjust, filters, draw, text, shapes, blur, watermark, plain background removal; saves in the same format, never as a ZIP |
| Recover only | INDD, PUB, QXD / QXP, PMD, ONE, CHM, DjVu, Pages, Keynote | Metadata, embedded pictures and readable text |

**Export to:** DOCX, ODT, RTF, PDF, HTML, Markdown, TXT, EPUB, XLSX, XLSB, XLS, ODS, CSV, TSV, JSON, PPTX, PNG and more.

## Known limits

- Proprietary layouts (InDesign, Publisher, QuarkXPress, PageMaker, OneNote) and DjVu / CHM compression can't be fully decoded in a browser; AnyDocument recovers their text, pictures and details instead.
- DRM-protected eBooks don't open. Macros are never run, and saving drops them.
- XLSX keeps cell styles, conditional formatting, charts and pictures. ODS and XLS exports keep values, formulas, number formats, merges and column widths, but not cell colours or bold.
- Pivot tables are saved as plain results. The Morph transition is approximated. ODT and RTF exports save tracked changes as accepted.
- PDFs made from documents are high-resolution pages with a searchable text layer; characters outside Latin scripts show correctly but are not in that layer.
- Editing a PDF line replaces it with a standard font (Helvetica, Times or Courier). Scanned text can't be edited (no OCR).

## Project layout

- `index.html` – the complete, ready-to-run app (built from `src/`).
- `src/` – source modules: `core.js` (shell and helpers), `kit.js` (ribbon, charts, equations), `docmodel.js` / `docedit.js` / `docxio.js` / `rich.js` (word processor and its formats), `pdf.js` / `pdfcrypt.js`, `engine.js` (formulas), `sheet.js` / `sheeted.js` / `xlsxio.js`, `slides.js` / `slidedraw.js` / `slideedit.js`, `imgedit.js`, `ebook.js`, `mail.js`, `code.js`, `fixed.js`, `app.js` (routing and home screen), plus `head.html` and `frame.html`.
- `build.sh` – joins `src/` back into `index.html`.
- `seo/` – `gen.py` generates the landing pages, sitemap, robots.txt, llms.txt and the home page's SEO block; `formats.py` holds the facts about each format. Run `python3 seo/gen.py` then `./build.sh` after changing them.
- `open-*-file-online.html` – one landing page per file format (127 pages).
- `*-converter.html` – one page per real conversion the app performs (50 pages).
- `file-formats.html`, `converters.html` – hub pages linking to all of the above.
- `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt`, `manifest.webmanifest`, `404.html`, `assets/` – search, AI-assistant and install metadata, icons and the social preview image.

## Security and quality

- Everything runs in the browser; files are never uploaded. Document HTML is sanitized (DOMPurify 3.5) and document styles are scoped so a file can't run script or restyle the app.
- `vercel.json` sets a Content-Security-Policy and other security headers, and cache rules.
- The latest release QA (format coverage, security, accessibility, SEO, performance) is in [`docs/QA-REPORT.md`](docs/QA-REPORT.md).

## SEO, GEO and AEO

- Every page has a unique title, description, canonical URL, Open Graph and Twitter card, and JSON-LD (WebApplication, WebPage, BreadcrumbList, HowTo, FAQPage, ItemList, Person).
- Each page opens with a direct "quick answer", then structured facts, steps and a visible FAQ that matches its schema.
- `llms.txt` and `llms-full.txt` give AI assistants a clean summary of every format and converter; `robots.txt` explicitly welcomes search and AI crawlers.
- The site address is set once in `seo/gen.py` (`SITE`, currently `https://anydocument.vercel.app/`). If the address changes, update it and regenerate.

## Built with

pdf.js, pdf-lib, SheetJS, JSZip, ExcelJS, mammoth, CodeMirror 5, marked, DOMPurify, Turndown, js-yaml, pako, KaTeX, html2pdf.js, html2canvas, jsPDF and Remix Icon, all loaded from jsDelivr.
