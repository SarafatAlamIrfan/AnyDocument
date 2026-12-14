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
| Word processing | DOCX, DOC, DOCM, DOTX, DOT, ODT, OTT, FODT, RTF, WPD, WPS, HWP, HWPX, WRI, ABW | Rich-text editor: styles, fonts, lists, tables, images, links, comments, table of contents, find & replace, page setup, read aloud, dictation |
| PDF | PDF (incl. PDF/A, PDF/X) | View, search, bookmarks, draw, highlight, add text and shapes, white-out, signatures, images, fill forms, rotate / reorder / insert / delete pages, merge, split, extract, edit properties |
| Spreadsheets | XLSX, XLS, XLSM, XLSB, XLTX, XLT, ODS, FODS, Numbers, CSV, TSV, DIF, SYLK | Grid editor with ~150 formulas, number formats, sort, filter, merge, freeze, charts, multiple sheets, undo |
| Presentations | PPTX, PPT, PPTM, PPSX, PPS, POTX, POT, ODP, FODP | Slide editor (text, shapes, images, tables), speaker notes, full-screen slideshow |
| eBooks | EPUB, MOBI, AZW, AZW3, PRC, PDB, FB2, FBZ, CBZ | Reader with contents, themes, typography, search, bookmarks; EPUB editing |
| Web, data & email | HTML, XHTML, MHT, XML, SVG, JSON, JSONL, YAML, EML, MSG, VCF, ICS | Code editor with live preview, tree views, validation, format conversion; email viewer and composer |
| Text & markup | TXT, MD, TEX, LOG, ASC, RST, AsciiDoc, INI, TOML, 30+ code languages | Syntax-highlighted editor, Markdown and LaTeX live preview, log filtering, encoding switch |
| Fixed layout & DTP | XPS, OXPS, PS, EPS, Scribus SLA, IDML | XPS rendering, PostScript source and preview, Scribus pages as editable frames |
| Recover only | INDD, PUB, QXD / QXP, PMD, ONE, CHM, DjVu, Pages, Keynote | Metadata, embedded pictures and readable text |

**Export to:** DOCX, ODT, RTF, PDF, HTML, Markdown, TXT, EPUB, XLSX, XLSB, XLS, ODS, CSV, TSV, JSON, PPTX, PNG and more.

## Known limits

- Proprietary layouts (InDesign, Publisher, QuarkXPress, PageMaker, OneNote) and DjVu / CHM compression can't be fully decoded in a browser; AnyDocument recovers their text, pictures and details instead.
- DRM-protected eBooks don't open. Macros are never run, and saving drops them.
- Spreadsheet exports keep values, formulas, number formats, merges and column widths, but not cell colours or bold.

## Project layout

- `index.html` – the complete, ready-to-run app (built from `src/`).
- `src/` – source modules: `core.js` (shell and helpers), `rich.js` (word processor and exporters), `pdf.js`, `sheet.js`, `slides.js`, `ebook.js`, `mail.js`, `code.js`, `fixed.js`, `app.js` (routing and home screen), plus `head.html` and `frame.html`.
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

pdf.js, pdf-lib, SheetJS, JSZip, docx-preview, mammoth, CodeMirror 5, marked, DOMPurify, Turndown, js-yaml, pako, KaTeX, html2pdf.js, PptxGenJS and Remix Icon, all loaded from jsDelivr.
