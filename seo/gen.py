#!/usr/bin/env python3
"""Generates AnyDocument's SEO landing pages, hubs, sitemap, robots.txt and llms.txt.
Usage: python3 seo/gen.py [output-folder]   (default: repository root)
Change SITE below if the app moves to another address (currently Vercel)."""
import json, os, sys, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from formats import F, ALIASES

SITE = 'https://anydocument.vercel.app/'
REPO = 'https://github.com/SarafatAlamIrfan/AnyDocument'
AUTHOR = 'Md Sarafat Alam Mozumder'
AUTHOR_URL = 'https://github.com/SarafatAlamIrfan'
TODAY = datetime.date.today().isoformat()
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..')
E = lambda s: html.escape(str(s), quote=True)

FAM = json.load(open(os.path.join(os.path.dirname(__file__), 'families.json')))
EXT = {}  # ext -> (family name, label, mode)
for f in FAM:
    for e, l, m in f['items']:
        if e in ALIASES: continue
        EXT[e] = (f['name'], l, m)

FAMKEY = {'Word processing & rich text': 'word', 'Fixed layout & page description': 'fixed', 'Plain text & markup': 'text',
          'Spreadsheets & tabular data': 'sheet', 'Presentations & slideshows': 'slides', 'Desktop publishing & page design': 'dtp',
          'eBooks & digital publications': 'ebook', 'Web, data & email': 'web', 'Code & images (bonus)': 'code'}
def fam(e): return FAMKEY[EXT[e][0]]
IMAGES = {'png', 'jpg', 'gif', 'webp', 'bmp'}
RECOVER = {e for e, v in EXT.items() if v[2] == 'recover'}

def exports(e):
    k = fam(e)
    W = ['DOCX', 'ODT', 'RTF', 'PDF', 'HTML', 'Markdown', 'TXT', 'EPUB']
    if e in ('pages', 'idml'): return W
    if e == 'key': return ['PPTX', 'PDF', 'HTML slideshow', 'TXT']
    if e == 'numbers': return ['XLSX', 'XLSB', 'XLS', 'ODS', 'CSV', 'TSV', 'JSON', 'HTML', 'PDF']
    if e in RECOVER: return ['TXT', 'DOCX (recovered text)', 'ZIP of embedded pictures']
    if k == 'word': return W
    if e == 'pdf': return ['PDF (with your edits)', 'DOCX (text)', 'TXT', 'PNG page images']
    if e in ('xps', 'oxps'): return ['PDF', 'SVG pages', 'TXT']
    if e == 'ai': return ['PDF', 'TXT']
    if k == 'fixed': return [e.upper() + ' source', 'TXT', 'HTML']
    if k == 'sheet': return ['XLSX', 'XLSB', 'XLS', 'ODS', 'FODS', 'CSV', 'TSV', 'JSON', 'HTML', 'PDF']
    if k == 'slides' or e == 'sla': return ['PPTX', 'PDF', 'HTML slideshow', 'TXT outline', 'DOCX outline']
    if k == 'ebook': return ['EPUB', 'DOCX', 'HTML', 'TXT']
    if e == 'md': return ['Markdown', 'HTML', 'DOCX', 'PDF', 'ODT', 'EPUB', 'TXT']
    if e == 'tex': return ['TeX', 'PDF', 'DOCX', 'HTML', 'TXT']
    if e in ('html', 'xhtml', 'mht'): return ['HTML', 'Markdown', 'DOCX (document mode)', 'TXT']
    if e in ('json', 'geojson', 'ipynb'): return ['JSON', 'YAML', 'XML', 'CSV', 'XLSX (via spreadsheet)', 'TXT']
    if e == 'yaml': return ['YAML', 'JSON', 'XML', 'CSV', 'TXT']
    if e in ('xml', 'rss', 'opml', 'plist'): return ['XML', 'JSON', 'YAML', 'CSV', 'TXT']
    if e == 'svg': return ['SVG', 'PNG', 'TXT']
    if e == 'eml': return ['EML', 'PDF', 'HTML', 'TXT', 'ZIP of attachments']
    if e == 'msg': return ['EML', 'PDF', 'HTML', 'TXT', 'ZIP of attachments']
    if e in IMAGES: return ['PNG', 'JPG', 'WebP', 'PDF']
    return [e.upper(), 'TXT', 'HTML']

CAN = {
 'word': ['Edit text with a full word-processor ribbon: paragraph styles, themes, fonts, sizes, colours, effects, drop caps, borders and shading',
          'Work with multilevel lists, tables with formulas and styles, pictures you can crop and wrap, shapes, charts and equations',
          'Set headers, footers, page numbers, columns, section breaks, watermarks and page borders, and see real pages in the print layout',
          'Track changes, add comments, compare two documents, and use find & replace with regular expressions',
          'Insert footnotes, endnotes, captions, cross-references, citations, an index and a table of contents, or run a mail merge',
          'Check spelling, have the text read aloud or dictate new text'],
 'pdf': ['Read with thumbnails, bookmarks, full-text search and smooth zoom',
         'Highlight, underline or strike out text, add sticky notes, stamps, arrows, shapes, links and freehand ink, and move or resize them later',
         'Change a line of text that is already on the page, or add new text and pictures',
         'Sign with a drawn or typed signature, fill in form fields right on the page, and create new form fields',
         'Redact for good, add a watermark or page numbers, crop pages, make the file smaller, and protect it with an AES-256 password',
         'Rotate, reorder, insert or delete pages, merge several PDFs, split into files and extract page ranges, with undo'],
 'sheet': ['Edit cells in a fast grid with a formula bar and more than 350 Excel-compatible functions, including XLOOKUP, LET, LAMBDA, FILTER and SORT',
           'Format with number formats, cell styles, borders, conditional formatting, merged cells and tables',
           'Sort, filter, freeze panes, group rows, validate data, remove duplicates, split text to columns, and use goal seek and subtotals',
           'Make pivot tables, sparklines and column, bar, line, area, pie and scatter charts that open as real charts in Excel'],
 'slides': ['Edit text, shapes, pictures, tables, charts, equations and diagrams on each slide',
            'Use themes, layouts, transitions and animations; align, group, rotate, crop and layer objects',
            'Add, duplicate, hide, reorder and delete slides, organise them in sections, and add comments and speaker notes',
            'Present full-screen with a presenter view, pen and laser pointer'],
 'ebook': ['Read with a table of contents, adjustable font size, typeface, line spacing and page width',
           'Switch between paper, sepia and night themes and keep your place between visits',
           'Search the whole book, add bookmarks, highlights and notes, and have chapters read aloud',
           'Edit the text, add, rename, move or delete sections, change the title and author, and save the book as EPUB'],
 'text': ['Edit with syntax highlighting, line numbers, code folding and bracket matching',
          'Find & replace with regular expressions, go to line, change case, sort and de-duplicate lines',
          'Reopen the file in another text encoding (UTF-8, UTF-16, Windows-1252, Shift_JIS, GBK and more) and switch line endings'],
 'web': ['Edit the source with syntax highlighting next to a live preview or tree view',
         'Validate, format and minify, and convert between JSON, YAML, XML and CSV'],
 'code': ['Edit with syntax highlighting, line numbers, folding and bracket matching', 'Find & replace with regular expressions and transform text'],
 'fixed': ['View the pages and read the document\'s details', 'Copy and search its text'],
 'dtp': ['See the file\'s details and embedded pictures', 'Recover the readable text and continue editing it as a document'],
}
EXTRA = {
 'md': ['See a live preview with GitHub-style tables, task lists and maths (KaTeX) as you type', 'Use toolbar buttons for headings, lists, links, images, code blocks, tables, footnotes, note boxes and a table of contents'],
 'tex': ['See a typeset preview of sections, lists, tables and equations (KaTeX) as you type'],
 'log': ['Filter lines by text or by level (errors, warnings, info, debug) and see counts for each level'],
 'html': ['Preview the page safely, switch scripts on or off, and edit the preview visually'],
 'json': ['Explore a collapsible tree view, sort keys and turn arrays of records into a spreadsheet'],
 'xml': ['Explore a collapsible tree view and run XPath queries'],
 'svg': ['See the image live while you edit its code, and export it as PNG'],
 'eml': ['Read the message with its headers and inline images, open or download attachments, reply, reply all, forward and compose new messages'],
 'msg': ['Read the message, sender, recipients and date, open or download attachments, and reply or forward as a new .eml'],
 'vcf': ['See every contact as a card with phone numbers, emails, company and address'],
 'ics': ['See every event as a card with date, time, location and description'],
 'xps': ['Pages are drawn as sharp vector graphics, using the fonts embedded in the file'],
 'oxps': ['Pages are drawn as sharp vector graphics, using the fonts embedded in the file'],
 'eps': ['See the document details and the embedded preview image, and read the text painted on the page'],
 'sla': ['Scribus pages open as editable frames you can move, resize and export'],
 'idml': ['Story text from every InDesign spread opens as an editable document'],
 'csv': ['The delimiter (comma, semicolon, tab or pipe) is detected automatically and leading zeros are kept'],
 'ppsx': ['The file opens straight into the full-screen slideshow, just like in PowerPoint'],
 'pps': ['The file opens straight into the full-screen slideshow, just like in PowerPoint'],
 'ppsm': ['The file opens straight into the full-screen slideshow, just like in PowerPoint'],
}
LIMIT = {
 'doc': 'Legacy binary Word files: text, paragraphs, tables and pictures are recovered; original fonts and exact layout are simplified. Save as DOCX to keep editing.',
 'dot': 'Legacy binary Word files: text, paragraphs, tables and pictures are recovered; original fonts and exact layout are simplified.',
 'docm': 'Macros are never run, for your safety, and saving writes a macro-free file.',
 'dotm': 'Macros are never run, for your safety, and saving writes a macro-free file.',
 'xlsm': 'Macros (VBA) are never run; values, formulas and formats open normally. Saving writes a macro-free workbook.',
 'xltm': 'Macros (VBA) are never run; saving writes a macro-free workbook.',
 'pptm': 'Macros are never run; slides open normally.', 'ppsm': 'Macros are never run; slides open normally.', 'potm': 'Macros are never run; slides open normally.',
 'ppt': 'Legacy PowerPoint files: slide text and pictures are recovered and rebuilt with simple title and body boxes.',
 'pps': 'Legacy PowerPoint shows: slide text and pictures are recovered and rebuilt with simple title and body boxes.',
 'pot': 'Legacy PowerPoint templates: slide text and pictures are recovered.',
 'wpd': 'WordPerfect formatting codes are removed; the text is kept.',
 'hwp': 'Text and pictures are recovered; complex layout objects are simplified. HWP 3.0 files are not supported.',
 'pages': 'Pages uses Apple\'s private format, so only the stored preview, pictures and recoverable text are shown. If the file includes a PDF preview, that opens instead. Export to Word from Pages for full fidelity.',
 'key': 'Keynote uses Apple\'s private format, so you get the stored slide preview, the presentation\'s pictures and recovered text. Export to PowerPoint from Keynote for full fidelity.',
 'numbers': 'Tables open as editable sheets; charts and Numbers styling are not carried over.',
 'djvu': 'DjVu pages use IW44 and JB2 compression that browsers cannot decode, so AnyDocument shows the document structure only. Convert to PDF in DjView first for full reading.',
 'chm': 'CHM content is LZX-compressed, which AnyDocument cannot unpack in the browser; you get the list of help pages and any readable text.',
 'indd': 'InDesign files are proprietary: you get stored page thumbnails, metadata and recovered story text. Export IDML or PDF from InDesign for full layout.',
 'indt': 'InDesign templates are proprietary: you get thumbnails, metadata and recovered text.',
 'pub': 'Publisher files are proprietary: text and pictures are recovered, not the layout.',
 'qxd': 'QuarkXPress files are proprietary: readable text and embedded pictures are recovered.', 'qxp': 'QuarkXPress files are proprietary: readable text and embedded pictures are recovered.',
 'pmd': 'PageMaker files are proprietary: readable text and embedded pictures are recovered.',
 'one': 'OneNote sections use Microsoft\'s revision-store format: the notes\' text and pictures are recovered.',
 'lwp': 'Lotus Word Pro files are proprietary: readable text and pictures are recovered.',
 'ps': 'Drawing PostScript needs a full interpreter such as Ghostscript, so AnyDocument shows the source, document details and page text rather than the rendered page.',
 'eps': 'The vector drawing itself is not rendered; you get the embedded preview (EPSI or TIFF header), details and text.',
 'epsi': 'The vector drawing itself is not rendered; the EPSI preview bitmap is shown.',
 'mobi': 'DRM-protected books cannot be opened.', 'azw': 'Most purchased AZW books are DRM-protected and cannot be opened; DRM-free files open normally.',
 'azw3': 'DRM-protected books cannot be opened; DRM-free KF8 files open normally.',
 'msg': 'Rich-text bodies are converted to readable formatting; Outlook-only items such as voting buttons are not shown.',
 'xlsx': 'Macros are never run, and pivot tables you make are saved as plain results rather than live Excel pivot tables.',
 'xls': 'Exports keep values, formulas, number formats, merged cells and column widths, but not cell colours or bold.',
 'ods': 'Exports keep values, formulas, number formats, merged cells and column widths, but not cell colours or bold.',
}
FAMLABEL = {'word': 'Word-processing document', 'fixed': 'Fixed-layout / page description', 'text': 'Plain text & markup', 'sheet': 'Spreadsheet / table',
            'slides': 'Presentation', 'dtp': 'Desktop publishing', 'ebook': 'eBook', 'web': 'Web, data or email', 'code': 'Code or image'}
def fit_desc(opts, lim=158):
    for a, b in opts:
        if len(a + b) <= lim: return a + b
    for a, b in opts:
        if len(a) <= lim: return a
    return opts[-1][0][:lim - 1].rsplit(' ', 1)[0] + '…'

MODE = {'edit': 'Open and edit', 'view': 'Open, read and export', 'recover': 'Recover text, pictures and details'}

def can(e):
    k = fam(e)
    if e in IMAGES: return ['Crop, resize, rotate, straighten and flip', 'Adjust brightness, contrast, colour and sharpness, or apply a filter', 'Add text, shapes, drawings, other pictures or a watermark', 'Blur or pixelate private details and remove a plain background', 'Save in the same format, or as PNG, JPG, WebP, BMP, ICO or PDF']
    if e in ('pages',): return ['See the stored page preview and pictures', 'Recover the document text and keep editing it as a Word-style document']
    if e == 'key': return ['See the stored slide preview and every picture as slides', 'Read recovered slide text', 'Export as PowerPoint or PDF']
    if e == 'numbers': return CAN['sheet']
    if e in RECOVER: return CAN['dtp'] + (['See the structure and page count'] if e == 'djvu' else [])
    base = CAN['slides'] if e == 'sla' else CAN['word'] if e == 'idml' else CAN[k]
    if e == 'ai': base = ['Open PDF-based Illustrator files with the full PDF toolset', 'Read the source of older PostScript-based files']
    return EXTRA.get(e, []) + base

# ---------------- converters (only conversions the app really performs) ----------------
CONV = [
 ('docx', 'pdf', 'Open the DOCX, then choose Save / Export ▸ PDF. Pages follow your paper size, orientation and margins.', 'Text, headings, lists, tables, images, colours, headers, footers and columns carry over. Line breaks can differ a little from Word when a font is not installed on your device.'),
 ('docx', 'odt', 'Open the DOCX and choose Save / Export ▸ OpenDocument text (.odt).', 'Headings, paragraph styles, bold, italic, colours, lists, tables, links and images carry over.'),
 ('docx', 'markdown', 'Open the DOCX and choose Save / Export ▸ Markdown (.md).', 'Headings, emphasis, lists, links, tables and code become Markdown. Colours and fonts are dropped because Markdown has no way to store them.'),
 ('docx', 'rtf', 'Open the DOCX and choose Save / Export ▸ Rich Text Format (.rtf).', 'Fonts, sizes, colours, alignment, lists, tables and PNG images carry over.'),
 ('docx', 'epub', 'Open the DOCX and choose Save / Export ▸ EPUB eBook. Each Heading 1 starts a new chapter.', 'Text, headings, lists, tables and images go into reflowable chapters with a table of contents.'),
 ('docx', 'html', 'Open the DOCX and choose Save / Export ▸ Web page (.html).', 'You get one self-contained page with the formatting and images.'),
 ('doc', 'docx', 'Open the old .doc file and choose Save / Export ▸ Word document (.docx).', 'Text, paragraphs, tables and pictures are recovered; original fonts and exact layout are simplified.'),
 ('odt', 'docx', 'Open the ODT and choose Save / Export ▸ Word document (.docx).', 'Headings, styles, lists, tables, links, footnote markers and images carry over.'),
 ('rtf', 'docx', 'Open the RTF and choose Save / Export ▸ Word document (.docx).', 'Fonts, colours, alignment, tables, links and embedded PNG/JPEG pictures carry over.'),
 ('wpd', 'docx', 'Open the WordPerfect file and choose Save / Export ▸ Word document (.docx).', 'The text is recovered; WordPerfect formatting codes are removed.'),
 ('hwp', 'docx', 'Open the Hangul file and choose Save / Export ▸ Word document (.docx).', 'Korean text and pictures are recovered; complex layout objects are simplified.'),
 ('pages', 'docx', 'Open the .pages file. If it contains a PDF preview, that opens; otherwise the recovered text opens as a document you can export as DOCX.', 'Only text is recovered from Apple\'s private format, not styles or layout.'),
 ('pdf', 'docx', 'Open the PDF and choose Save / Export ▸ Word document, text and headings (.docx).', 'Headings, paragraphs, bullet lists, bold and italics become editable text with page breaks. Page layout and images are not rebuilt, and scanned PDFs without a text layer give no text (there is no OCR).'),
 ('pdf', 'png', 'Open the PDF and choose Save / Export ▸ This page as a picture (.png), or All pages as PNG pictures (.zip).', 'Pages are rendered at high resolution, with your notes and edits included.'),
 ('pdf', 'txt', 'Open the PDF and choose Save / Export ▸ Plain text (.txt).', 'All selectable text is extracted page by page. Scanned pages without a text layer give no text.'),
 ('xlsx', 'csv', 'Open the workbook, pick the sheet you need and choose Save / Export ▸ CSV.', 'Values are exported as displayed, with UTF-8 encoding so accents and non-Latin scripts survive in Excel.'),
 ('csv', 'xlsx', 'Open the CSV and choose Save / Export ▸ Excel workbook (.xlsx).', 'The delimiter is detected automatically; numbers become real numbers while codes with leading zeros stay as text.'),
 ('xls', 'xlsx', 'Open the old .xls workbook and choose Save / Export ▸ Excel workbook (.xlsx).', 'Values, formulas, number formats, merged cells and column widths carry over.'),
 ('ods', 'xlsx', 'Open the ODS and choose Save / Export ▸ Excel workbook (.xlsx).', 'Every sheet with its values, formulas, number formats and merges carries over.'),
 ('xlsx', 'ods', 'Open the XLSX and choose Save / Export ▸ OpenDocument spreadsheet (.ods).', 'Every sheet with its values, formulas, number formats and merges carries over.'),
 ('xlsx', 'json', 'Open the workbook and choose Save / Export ▸ JSON rows. The first row becomes the property names.', 'Each row becomes one JSON object, ready for scripts and APIs.'),
 ('numbers', 'xlsx', 'Open the .numbers file and choose Save / Export ▸ Excel workbook (.xlsx).', 'Tables become sheets with their values; charts and Numbers styling are not carried over.'),
 ('pptx', 'pdf', 'Open the presentation and choose Save / Export ▸ PDF. Each slide becomes one page at the slide\'s own size.', 'Text, shapes, pictures, tables, charts and backgrounds are drawn as they look in AnyDocument.'),
 ('ppt', 'pptx', 'Open the old .ppt file and choose Save / Export ▸ PowerPoint (.pptx).', 'Slide text and pictures are recovered and rebuilt with simple title and body boxes.'),
 ('odp', 'pptx', 'Open the ODP and choose Save / Export ▸ PowerPoint (.pptx).', 'Text frames, shapes, pictures, tables and speaker notes carry over.'),
 ('key', 'pptx', 'Open the .key file and choose Save / Export ▸ PowerPoint (.pptx).', 'You get the stored slide preview, the presentation\'s pictures and recovered text, not editable Keynote slides.'),
 ('md', 'docx', 'Open or write the Markdown and choose Save / Export ▸ Word document (.docx).', 'Headings become real Word heading styles; lists, tables, links, code blocks and images carry over.'),
 ('md', 'pdf', 'Open the Markdown and choose Save / Export ▸ PDF.', 'The rendered preview, including tables and maths, is laid out on A4 pages.'),
 ('md', 'html', 'Open the Markdown and choose Save / Export ▸ Web page (.html).', 'You get a clean standalone page with GitHub-style tables, task lists and maths.'),
 ('html', 'markdown', 'Open the HTML and choose Save / Export ▸ Markdown (.md).', 'Headings, links, lists, emphasis, tables and code become Markdown; scripts and styles are removed.'),
 ('html', 'docx', 'Open the HTML, click "Open as a Word-style document", then choose Save / Export ▸ Word document (.docx).', 'Text, headings, lists, tables, links and images carry over; scripts are removed.'),
 ('json', 'yaml', 'Open the JSON and choose Convert to… ▸ YAML in the toolbar.', 'Nested objects and arrays keep their structure.'),
 ('yaml', 'json', 'Open the YAML and choose Convert to… ▸ JSON in the toolbar.', 'Anchors and aliases are resolved; multi-document YAML becomes an array.'),
 ('xml', 'json', 'Open the XML and choose Convert to… ▸ JSON in the toolbar.', 'Attributes become "@name" keys and repeated elements become arrays.'),
 ('json', 'csv', 'Open the JSON and choose Convert to… ▸ CSV in the toolbar.', 'An array of objects becomes rows, with one column per key; nested values are kept as JSON text.'),
 ('json', 'xml', 'Open the JSON and choose Convert to… ▸ XML in the toolbar.', 'Keys become elements and arrays become repeated elements.'),
 ('epub', 'docx', 'Open the EPUB and choose Save / Export ▸ Word document (.docx).', 'All chapters are joined into one document, with a page break between chapters.'),
 ('epub', 'txt', 'Open the EPUB and choose Save / Export ▸ Plain text (.txt).', 'All chapters are exported as plain text in reading order.'),
 ('mobi', 'epub', 'Open the MOBI and choose Save / Export ▸ EPUB eBook (.epub).', 'Chapters and pictures carry over. DRM-protected books cannot be opened.'),
 ('azw3', 'epub', 'Open the AZW3 and choose Save / Export ▸ EPUB eBook (.epub).', 'Chapters and pictures carry over. DRM-protected books cannot be opened.'),
 ('fb2', 'epub', 'Open the FB2 and choose Save / Export ▸ EPUB eBook (.epub).', 'Sections become chapters, with the cover, pictures, poems and footnotes.'),
 ('eml', 'pdf', 'Open the .eml and choose Save / Export ▸ PDF.', 'You get the sender, recipients, date, subject and the formatted message body.'),
 ('msg', 'eml', 'Open the Outlook .msg and choose Save / Export ▸ Email message (.eml).', 'Sender, recipients, subject, HTML or text body and attachments carry over, so any mail app can open it.'),
 ('msg', 'pdf', 'Open the Outlook .msg and choose Save / Export ▸ PDF.', 'You get the message header and body as a printable page.'),
 ('xps', 'pdf', 'Open the XPS or OXPS file and choose Save / Export ▸ PDF.', 'Each page is rendered at high resolution into the PDF.'),
 ('tex', 'pdf', 'Open the .tex file and choose Save / Export ▸ Preview as PDF.', 'Sections, lists, tables and equations are typeset with KaTeX. Custom packages and macros are approximated, so use a full TeX system for publication.'),
 ('svg', 'png', 'Open the SVG and click Export PNG in the toolbar.', 'The drawing is rendered at up to 1600 pixels wide on a transparent background.'),
 ('png', 'pdf', 'Open the PNG and choose Save / Export ▸ PDF.', 'The image becomes one PDF page at its own size; rotation and flips you made are applied.'),
 ('jpg', 'pdf', 'Open the JPG and choose Save / Export ▸ PDF.', 'The photo becomes one PDF page at its own size; rotation and flips you made are applied.'),
 ('webp', 'png', 'Open the WebP image and choose Save / Export ▸ PNG image.', 'Transparency is kept; rotation and flips you made are applied.'),
]
DSTNAME = {'pdf': 'PDF', 'odt': 'ODT', 'markdown': 'Markdown', 'rtf': 'RTF', 'epub': 'EPUB', 'html': 'HTML', 'docx': 'Word (DOCX)', 'png': 'PNG', 'txt': 'Text',
           'csv': 'CSV', 'xlsx': 'Excel (XLSX)', 'ods': 'ODS', 'json': 'JSON', 'pptx': 'PowerPoint (PPTX)', 'yaml': 'YAML', 'xml': 'XML', 'eml': 'EML'}
SRCNAME = {'md': 'Markdown', 'tex': 'LaTeX', 'pdf': 'PDF', 'docx': 'Word (DOCX)', 'doc': 'Word DOC', 'pages': 'Pages', 'key': 'Keynote', 'numbers': 'Numbers', 'msg': 'Outlook MSG'}
def cslug(s, d): return f'{"markdown" if s=="md" else "latex" if s=="tex" else s}-to-{d}-converter.html'
def fslug(e): return f'open-{e}-file-online.html'
def sn(s): return SRCNAME.get(s, s.upper())
def dn(d): return DSTNAME.get(d, d.upper())

# ---------------- templates ----------------
CSS = '''/* AnyDocument landing pages: steel desk, white paper, red accent (matches the app). */
:root{color-scheme:light dark;--desk:light-dark(#eceff2,#16191c);--panel:light-dark(#fff,#1f2428);--panel2:light-dark(#f2f4f6,#262b30);--ink:light-dark(#0d0f11,#e8ebee);--mute:light-dark(#4a545e,#9aa5ae);--line:light-dark(#d5dbe0,#353c42);--acc:#d61f15;--acc-t:light-dark(#d61f15,#ff6b61);--link:light-dark(#1240e0,#8aa6ff)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:72px}
body{margin:0;background:var(--desk);color:var(--ink);font:17px/1.65 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
a{color:var(--link)}h1,h2,h3{font-family:"Inter Tight",Inter,system-ui,sans-serif;letter-spacing:-.01em;line-height:1.15;text-wrap:balance}
h1{font-size:clamp(32px,4.4vw,48px);margin:.2em 0 .35em}h2{font-size:clamp(23px,2.6vw,30px);margin:1.6em 0 .5em}h3{font-size:19px;margin:1.2em 0 .3em}
.top{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line)}
.top nav{max-width:1120px;margin:auto;display:flex;align-items:center;gap:6px 18px;padding:10px max(4vw,16px);flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:8px;font:700 18px "Inter Tight",sans-serif;color:var(--ink);text-decoration:none;margin-right:auto}
.brand img{width:28px;height:28px}.top nav a:not(.brand){color:var(--ink);text-decoration:none;font-size:15px}.top nav a:not(.brand):hover{color:var(--acc-t)}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--acc);color:#fff!important;text-decoration:none;font-weight:600;padding:12px 20px;border-radius:8px;min-height:44px}
.cta.alt{background:var(--panel);color:var(--ink)!important;border:1px solid var(--line)}
main{max-width:1120px;margin:auto;padding:20px max(4vw,16px) 40px}
.hero{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center;padding:18px 0 8px}
.hero p.lead{font-size:19px;color:var(--mute);max-width:60ch}.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.sheet{background:#fff;color:#111;border-radius:6px;box-shadow:0 2px 6px #0002,0 18px 40px #0002;padding:24px 22px;height:250px;position:relative;max-width:230px;justify-self:center;width:100%;transform:rotate(3deg)}
.sheet i{display:block;height:9px;border-radius:5px;background:#e3e7ea;margin:0 0 12px}.sheet i.t{height:15px;width:58%;background:#c3cbd2;margin-bottom:20px}.sheet i.s{width:78%}
.sheet b{position:absolute;right:16px;bottom:16px;background:var(--acc);color:#fff;font:700 15px "Inter Tight",sans-serif;padding:5px 10px;border-radius:5px}
.answer{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:10px;padding:16px 20px;margin:22px 0}
.answer strong{display:block;font-family:"Inter Tight",sans-serif;font-size:18px;margin-bottom:4px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:6px 22px 18px;margin:18px 0}
table{border-collapse:collapse;width:100%;font-size:16px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{width:34%;color:var(--mute);font-weight:500}
ol.steps{counter-reset:s;list-style:none;padding:0}ol.steps li{counter-increment:s;position:relative;padding:4px 0 10px 46px}ol.steps li::before{content:counter(s);position:absolute;left:0;top:2px;width:32px;height:32px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font:700 15px "Inter Tight",sans-serif}
.chips{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.chips a{display:inline-block;padding:6px 11px;border:1px solid var(--line);border-radius:7px;background:var(--panel);text-decoration:none;color:var(--ink);font-size:15px}.chips a:hover{border-color:var(--acc-t)}
details{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 18px;margin:10px 0}summary{cursor:pointer;font-weight:600;font-size:17px}details p{margin:.6em 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:14px}.grid .card{margin:0}
.crumbs{font-size:14px;color:var(--mute);margin:0}.crumbs a{color:var(--mute)}.meta{font-size:14px;color:var(--mute)}
footer{background:var(--panel);border-top:1px solid var(--line);margin-top:30px}footer div{max-width:1120px;margin:auto;padding:24px max(4vw,16px);font-size:14px;color:var(--mute);display:grid;gap:10px}
footer a{color:var(--mute)}
@media(max-width:760px){.hero{grid-template-columns:1fr}.sheet{display:none}.top nav a.hide-s{display:none}th{width:42%}.top nav{gap:6px 14px}.cta{padding:10px 14px}}
@media(max-width:760px){.top nav{flex-wrap:nowrap}.top nav a{white-space:nowrap}.top nav .cta{padding:8px 12px;min-height:40px;font-size:14px}.brand{font-size:16px}}@media (max-width:370px){.top nav a[href="file-formats.html"]{display:none}.top nav{gap:6px 10px}}
@media(max-width:430px){.top nav a[href="converters.html"]{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
'''

def jsonld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('<', '\\u003c') + '</script>'

PERSON = {'@type': 'Person', '@id': SITE + '#author', 'name': AUTHOR, 'url': AUTHOR_URL, 'sameAs': [AUTHOR_URL]}
APPREF = {'@id': SITE + '#app'}

def layout(path, title, desc, h1html, body, ld, crumbs, keywords, og_title=None):
    url = SITE + path
    crumb_ld = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + p} for i, (n, p) in enumerate(crumbs)]}
    page_ld = {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '#website'},
               'about': APPREF, 'author': {'@id': SITE + '#author'}, 'dateModified': TODAY, 'breadcrumb': crumb_ld,
               'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + 'assets/og-image.png'}}
    graph = {'@context': 'https://schema.org', '@graph': [page_ld, PERSON] + ld}
    crumbs_html = ' › '.join(f'<a href="{p or "./"}">{E(n)}</a>' if i < len(crumbs) - 1 else E(n) for i, (n, p) in enumerate(crumbs))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="{E(keywords)}">
<meta name="author" content="{E(AUTHOR)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#e8251a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AnyDocument">
<meta property="og:title" content="{E(og_title or title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AnyDocument: open, edit and convert any document in your browser">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(og_title or title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}assets/og-image.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{jsonld(graph)}
</head>
<body>
<header class="top"><nav aria-label="Main">
<a class="brand" href="./"><img src="assets/favicon.svg" alt="" width="28" height="28">AnyDocument</a>
<a href="file-formats.html">File formats</a><a href="converters.html">Converters</a><a class="hide-s" href="./#faq">FAQ</a><a class="hide-s" href="{REPO}">GitHub</a>
<a class="cta" href="./">Open app</a>
</nav></header>
<main>
<p class="crumbs">{crumbs_html}</p>
{h1html}
{body}
<p class="meta">Last updated {datetime.date.fromisoformat(TODAY).strftime("%-d %B %Y")} · Made by <a href="{AUTHOR_URL}" rel="author">{E(AUTHOR)}</a></p>
</main>
<footer><div>
<nav aria-label="Popular formats"><strong>Popular:</strong> {" · ".join(f'<a href="{fslug(e)}">{e.upper()} viewer</a>' for e in ["docx","pdf","xlsx","pptx","epub","csv","md","json","eml","msg"])}</nav>
<nav aria-label="Popular converters"><strong>Convert:</strong> {" · ".join(f'<a href="{cslug(s,d)}">{sn(s)} to {dn(d)}</a>' for s,d in [("docx","pdf"),("pdf","docx"),("xlsx","csv"),("csv","xlsx"),("pptx","pdf"),("md","docx"),("json","yaml"),("msg","eml")])}</nav>
<p>AnyDocument is a free, open-source document viewer, editor and converter that runs entirely in your browser. Files are processed on your device and never uploaded. Source code on <a href="{REPO}">GitHub</a>.</p>
</div></footer>
</body>
</html>
'''

def faq_ld(qa): return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}
def howto_ld(name, steps, url): return {'@type': 'HowTo', 'name': name, 'totalTime': 'PT1M', 'tool': [{'@type': 'HowToTool', 'name': 'AnyDocument (free, in the browser)'}],
                                         'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': s[0], 'text': s[1], 'url': url + f'#step-{i+1}'} for i, s in enumerate(steps)]}
def faq_html(qa): return '<h2 id="faq">Frequently asked questions</h2>' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in qa)
def steps_html(steps): return '<ol class="steps">' + ''.join(f'<li id="step-{i+1}"><strong>{E(a)}.</strong> {E(b)}</li>' for i, (a, b) in enumerate(steps)) + '</ol>'

pages = []  # (path, priority)

def format_page(e):
    name, origin, about = F[e]
    famname, label, mode = EXT[e]
    k = fam(e); U = e.upper(); ex = exports(e)
    verb = 'Viewer, Editor & Converter' if mode == 'edit' else 'Viewer & Converter' if mode == 'view' else 'Viewer & Content Recovery'
    title = f'Open {U} Files Online Free – {U} {verb} | AnyDocument'
    if len(title) > 68: title = f'Open {U} Files Online Free – {U} {verb.split(" &")[0]} | AnyDocument'
    if len(title) > 68: title = f'Open {U} Files Online Free – {U} {verb.split(" &")[0]}'
    alias = [a for a, t in ALIASES.items() if t == e]
    VP = {'edit': f'Open and edit {U}', 'view': f'Read and export {U}', 'recover': f'Recover text and pictures from {U}'}.get(mode, f'Open {U}')
    desc = fit_desc([
        (f'Open .{e} ({name}) files free online. {VP} in your browser, then save as {", ".join(ex[:3])}.', ' No sign-up; your file never leaves your device.'),
        (f'Open .{e} ({name}) files free online. {VP}, then save as {", ".join(ex[:2])}.', ' No sign-up; files stay on your device.'),
        (f'Open .{e} files free online. {VP} in your browser, then save as {", ".join(ex[:2])}.', ' No sign-up; files stay on your device.'),
        (f'Open .{e} files free online. {VP} in your browser.', ' No sign-up; files stay on your device.'),
    ])
    conv_here = [(s, d) for s, d, *_ in CONV if s == e]
    conv_to = [(s, d) for s, d, *_ in CONV if d == e or (d == 'markdown' and e == 'md')]
    steps = [('Open AnyDocument', 'Go to the AnyDocument app in any modern browser on Windows, macOS, Linux, Android or iPhone. Nothing to install and no account needed.'),
             (f'Choose your .{e} file', f'Click Open (or press Ctrl+O), or drag the .{e} file onto the page. It is read on your device; nothing is uploaded.'),
             ('View or edit it' if mode == 'edit' else 'Read it' if mode == 'view' else 'Review what was recovered',
              f'The file opens in the {"matching editor" if mode == "edit" else "matching viewer"}, with tools in the ribbon at the top.'),
             ('Save or convert', f'Open Save / Export and pick a format: {", ".join(ex)}.')]
    qa = [(f'How do I open a .{e} file without {"Microsoft Office" if k in ("word","sheet","slides") else "special software"}?',
           f'Open AnyDocument in your browser, click Open and choose the .{e} file. It opens in seconds with no installation, sign-up or upload.'),
          (f'Is this {U} {"viewer" if mode != "edit" else "editor"} free?', 'Yes. AnyDocument is completely free, has no account, no watermark and no file-size paywall, and its source code is public on GitHub.'),
          (f'Is my {U} file uploaded to a server?', 'No. AnyDocument processes files inside your browser tab, so the file stays on your device. Only the open-source reader libraries are downloaded from a CDN.'),
          (f'Can I edit a {U} file online?', ('Yes. ' + can(e)[0] + '.') if mode == 'edit' else (f'You can read it and export it as {", ".join(ex[:3])}. ' + (LIMIT.get(e, '')))),
          (f'What can I convert {U} to?', f'AnyDocument can save a .{e} file as {", ".join(ex)}.'),
          (f'Does it work on Mac, iPhone, Android and Linux?', 'Yes. It runs in any modern browser, including Chrome, Edge, Brave, Firefox and Safari, on desktop and mobile.')]
    if e in LIMIT: qa.append((f'Are there any limits when opening {U} files?', LIMIT[e]))
    if alias: qa.append((f'Does it also open .{alias[0]} files?', f'Yes. .{alias[0]} is another extension for the same format and opens the same way.'))
    related = [x for x in EXT if fam(x) == k and x != e][:14]
    body = f'''<section class="hero">
<div><p class="lead">AnyDocument opens <strong>.{e}</strong> files ({E(name)}) right in your browser — free, with no sign-up and no upload. {E(MODE[mode])}, then save as {E(", ".join(ex[:4]))}.</p>
<div class="acts"><a class="cta" href="./">Open a .{e} file now</a><a class="cta alt" href="file-formats.html">All 130+ formats</a></div></div>
<div class="sheet" aria-hidden="true"><i class="t"></i><i></i><i class="s"></i><i></i><i class="s"></i><i></i><i></i><b>.{U}</b></div>
</section>
<div class="answer"><strong>Quick answer: how do I open a .{e} file?</strong>Go to AnyDocument, click <em>Open</em> and choose your .{e} file. It opens instantly in your browser on any device. {E(MODE[mode])} it, then use <em>Save / Export</em> to download it as {E(" or ".join(ex[:2]))}. Your file never leaves your computer.</div>
<h2>What is a .{U} file?</h2>
<div class="card"><p>{E(about)}</p>
<table><tbody>
<tr><th scope="row">Full name</th><td>{E(name)}</td></tr>
<tr><th scope="row">Created by</th><td>{E(origin)}</td></tr>
<tr><th scope="row">Type</th><td>{E(FAMLABEL[k])}</td></tr>
{f'<tr><th scope="row">Also known as</th><td>{", ".join("."+a for a in alias)}</td></tr>' if alias else ''}
<tr><th scope="row">AnyDocument support</th><td>{E(MODE[mode])}</td></tr>
<tr><th scope="row">Save / convert to</th><td>{E(", ".join(ex))}</td></tr>
<tr><th scope="row">Price</th><td>Free, no account</td></tr>
</tbody></table></div>
<h2>What you can do with {U} files</h2>
<ul>{''.join(f'<li>{E(x)}</li>' for x in can(e))}</ul>
{f'<div class="answer"><strong>Good to know</strong>{E(LIMIT[e])}</div>' if e in LIMIT else ''}
<h2>How to open a {U} file online</h2>
{steps_html(steps)}
{('<h2>Convert ' + U + ' files</h2><ul class="chips">' + ''.join(f'<li><a href="{cslug(s,d)}">{sn(s)} to {dn(d)}</a></li>' for s,d in conv_here) + '</ul>') if conv_here else ''}
{('<h2>Convert to ' + U + '</h2><ul class="chips">' + ''.join(f'<li><a href="{cslug(s,d)}">{sn(s)} to {dn(d)}</a></li>' for s,d in conv_to) + '</ul>') if conv_to else ''}
{faq_html(qa)}
<h2>Related formats</h2>
<ul class="chips">{''.join(f'<li><a href="{fslug(x)}">.{x} — {E(F[x][0])}</a></li>' for x in related)}</ul>
'''
    h1 = f'<h1>Open .{U} files online — free {U} {verb.lower().replace("&","and")}</h1>'
    kw = f'open {e} file online, {e} viewer, {e} editor online, {e} reader, {e} file, what is a {e} file, how to open {e} file, {e} to {ex[0].split()[0].lower()}, free {e} viewer, {name.lower()}'
    ld = [{'@type': 'SoftwareApplication', '@id': SITE + '#app', 'name': 'AnyDocument', 'url': SITE, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any (web browser)',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'isAccessibleForFree': True, 'author': {'@id': SITE + '#author'}},
          howto_ld(f'How to open a .{e} file online', steps, SITE + fslug(e)), faq_ld(qa)]
    path = fslug(e)
    open(os.path.join(OUT, path), 'w').write(layout(path, title, desc, h1, body, ld, [('AnyDocument', ''), ('File formats', 'file-formats.html'), (f'.{U}', path)], kw))
    pages.append((path, '0.8'))

def conv_page(s, d, how, keeps):
    S, D = sn(s), dn(d); path = cslug(s, d)
    title = f'{S} to {D} Converter – Free & Private | AnyDocument'
    if len(title) > 65: title = f'{S} to {D} Converter – Free, No Upload'
    desc = fit_desc([(f'Convert {S} to {D} free in your browser. No upload, no sign-up, no watermark:', f' open the .{s} file and save it as {D}.'),(f'Convert {S} to {D} free in your browser.', ' No upload, no sign-up, no watermark.')])
    steps = [('Open AnyDocument', 'Go to the AnyDocument app in any browser. Nothing to install.'),
             (f'Open your {S} file', f'Click Open or drag the .{s} file onto the page. It is processed on your device, not uploaded.'),
             ('Review or edit (optional)', 'Make any changes you want before converting.'),
             (f'Save as {D}', how)]
    qa = [(f'How do I convert {S} to {D} for free?', f'Open the file in AnyDocument, then {how[0].lower() + how[1:]} It is free with no account or watermark.'),
          (f'Is it safe to convert {S} files online here?', 'Yes. The conversion happens inside your browser, so the file is never uploaded to a server.'),
          (f'What is kept when converting {S} to {D}?', keeps),
          ('Is there a file-size or daily limit?', 'There is no artificial limit; very large files are limited only by your device\'s memory.'),
          ('Does it work on a phone?', 'Yes. It works in mobile browsers on Android and iPhone as well as on desktop.')]
    others = [(a, b) for a, b, *_ in CONV if (a == s or b == d) and (a, b) != (s, d)][:10]
    body = f'''<section class="hero"><div>
<p class="lead">Turn <strong>{E(S)}</strong> files into <strong>{E(D)}</strong> right in your browser — free, private and instant. Nothing is uploaded and there is no watermark.</p>
<div class="acts"><a class="cta" href="./">Convert a {E(S)} file now</a><a class="cta alt" href="converters.html">All converters</a></div></div>
<div class="sheet" aria-hidden="true"><i class="t"></i><i></i><i class="s"></i><i></i><i class="s"></i><i></i><b>{E(D.split()[0])}</b></div></section>
<div class="answer"><strong>Quick answer: how to convert {E(S)} to {E(D)}</strong>Open the file in AnyDocument (free, in your browser). {E(how)}</div>
<h2>Step by step</h2>{steps_html(steps)}
<h2>What carries over</h2><div class="card"><p>{E(keeps)}</p></div>
<h2>About the formats</h2>
<div class="grid"><div class="card"><h3><a href="{fslug(s)}">{E(F[s][0])} (.{s})</a></h3><p>{E(F[s][2])}</p></div>
{f'<div class="card"><h3><a href="{fslug("md" if d=="markdown" else d)}">{E(F["md" if d=="markdown" else d][0])}</a></h3><p>{E(F["md" if d=="markdown" else d][2])}</p></div>' if ("md" if d=="markdown" else d) in F else ''}</div>
{faq_html(qa)}
<h2>More converters</h2><ul class="chips">{"".join(f'<li><a href="{cslug(a,b)}">{sn(a)} to {dn(b)}</a></li>' for a,b in others)}</ul>
'''
    h1 = f'<h1>{E(S)} to {E(D)} converter — free, online and private</h1>'
    kw = f'{s} to {d}, convert {s} to {d}, {s} to {d} converter, {s} to {d} online free, {S.lower()} to {D.lower()}, change {s} to {d}'
    ld = [{'@type': 'SoftwareApplication', '@id': SITE + '#app', 'name': 'AnyDocument', 'url': SITE, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any (web browser)',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'isAccessibleForFree': True},
          howto_ld(f'How to convert {S} to {D}', steps, SITE + path), faq_ld(qa)]
    open(os.path.join(OUT, path), 'w').write(layout(path, title, desc, h1, body, ld, [('AnyDocument', ''), ('Converters', 'converters.html'), (f'{S} to {D}', path)], kw))
    pages.append((path, '0.7'))

def hubs():
    groups = ''
    for f in FAM:
        items = [i for i in f['items'] if i[0] not in ALIASES]
        groups += f'<h2>{E(f["name"])}</h2><div class="card"><table><tbody>' + ''.join(
            f'<tr><th scope="row"><a href="{fslug(e)}">.{e}</a></th><td>{E(F[e][0])} — {E(MODE[m].lower())}</td></tr>' for e, l, m in items) + '</tbody></table></div>'
    lst = {'@type': 'ItemList', 'name': 'File formats AnyDocument opens', 'numberOfItems': len(EXT),
           'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + fslug(e), 'name': F[e][0]} for i, e in enumerate(EXT)]}
    body = f'<p class="lead" style="font-size:19px;color:var(--mute)">AnyDocument opens {len(EXT)}+ file formats in your browser for free. Pick a format to see what it is, how to open it and what you can convert it to.</p><div class="acts"><a class="cta" href="./">Open a file now</a></div>' + groups
    open(os.path.join(OUT, 'file-formats.html'), 'w').write(layout('file-formats.html', f'All {len(EXT)}+ File Formats – Free Online Viewer & Editor | AnyDocument',
        f'Every file format AnyDocument opens for free in your browser: Word, PDF, Excel, PowerPoint, OpenDocument, EPUB, Kindle, Markdown, LaTeX, JSON, XML, email and more.',
        '<h1>Every file format AnyDocument opens</h1>', body, [lst], [('AnyDocument', ''), ('File formats', 'file-formats.html')],
        'file formats list, open any file online, universal file viewer, document formats, file extension list'))
    pages.append(('file-formats.html', '0.9'))
    rows = ''.join(f'<tr><th scope="row"><a href="{cslug(s,d)}">{sn(s)} to {dn(d)}</a></th><td>{E(k[0] if False else keeps)}</td></tr>' for s, d, how, keeps in CONV)
    lst2 = {'@type': 'ItemList', 'name': 'Free document converters', 'numberOfItems': len(CONV),
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + cslug(s, d), 'name': f'{sn(s)} to {dn(d)}'} for i, (s, d, *_) in enumerate(CONV)]}
    body = f'<p class="lead" style="font-size:19px;color:var(--mute)">Convert documents for free without uploading them. Each converter runs inside your browser with AnyDocument.</p><div class="acts"><a class="cta" href="./">Open the converter</a></div><div class="card"><table><tbody>{rows}</tbody></table></div>'
    open(os.path.join(OUT, 'converters.html'), 'w').write(layout('converters.html', f'{len(CONV)} Free Document Converters – No Upload | AnyDocument',
        'Free, private document converters that run in your browser: DOCX to PDF, PDF to Word, XLSX to CSV, PPTX to PDF, Markdown to DOCX, JSON to YAML, MSG to EML and more.',
        '<h1>Free document converters that never upload your files</h1>', body, [lst2], [('AnyDocument', ''), ('Converters', 'converters.html')],
        'document converter, file converter online free, convert documents without upload, private file converter'))
    pages.append(('converters.html', '0.9'))

def extras():
    allp = [('', '1.0')] + pages
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    for p, pr in allp:
        img = f'<image:image><image:loc>{SITE}docs/screenshot.png</image:loc><image:title>AnyDocument home screen</image:title></image:image>' if p == '' else ''
        sm += f'<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority>{img}</url>\n'
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm + '</urlset>\n')
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'CCBot', 'DuckDuckBot', 'YandexBot', 'Amazonbot', 'meta-externalagent', 'MistralAI-User', 'cohere-ai']
    open(os.path.join(OUT, 'robots.txt'), 'w').write('# AnyDocument welcomes search engines and AI assistants.\nUser-agent: *\nAllow: /\n\n' + ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + f'Sitemap: {SITE}sitemap.xml\n')
    feats = ['Opens 130+ file formats in the browser: Word (DOCX, DOC, ODT, RTF, WPD, HWP), PDF, Excel (XLSX, XLS, ODS, CSV, Numbers), PowerPoint (PPTX, PPT, ODP), eBooks (EPUB, MOBI, AZW3, FB2), Markdown, LaTeX, HTML, XML, JSON, YAML, email (EML, MSG), XPS and more.',
             'Edits documents with a word-processor ribbon, spreadsheets with 350+ formulas, pivot tables and charts, and presentations with themes, animations and a presenter view.',
             'PDF tools: annotate, edit text, sign, fill and create forms, redact, password-protect, compress, merge, split, extract, rotate and reorder pages. Image editor: crop, resize, adjust, draw, blur and remove plain backgrounds.',
             'Converts between formats: DOCX/ODT/RTF/PDF/HTML/Markdown/EPUB, XLSX/XLS/ODS/CSV/JSON, PPTX/PDF, JSON/YAML/XML/CSV, MSG/EML and more.',
             'Private: files are processed locally in the browser and never uploaded. Free, no account, no watermark, open source.',
             'Honest limits: proprietary layouts (InDesign, Publisher, QuarkXPress, PageMaker, OneNote), DjVu and CHM content can only be recovered as text, pictures and details; DRM-protected eBooks do not open; macros are never run.']
    llms = f'# AnyDocument\n\n> Free, open-source online document viewer, editor and converter that runs entirely in the web browser. It opens 130+ file formats and never uploads the user\'s files. Made by {AUTHOR}.\n\n- App: {SITE}\n- Source code: {REPO}\n\n## Key facts\n' + ''.join(f'- {x}\n' for x in feats)
    llms += '\n## How to use\n1. Open ' + SITE + '\n2. Click Open (Ctrl+O) or drag a file onto the page.\n3. View or edit it.\n4. Use Save / Export to download it in another format.\n\n## Hubs\n' + f'- [All file formats]({SITE}file-formats.html): what each format is and how to open it\n- [All converters]({SITE}converters.html): free private conversions\n\n## File format pages\n'
    llms += ''.join(f'- [{F[e][0]} (.{e})]({SITE}{fslug(e)}): {MODE[EXT[e][2]]}; saves as {", ".join(exports(e))}\n' for e in EXT)
    llms += '\n## Converter pages\n' + ''.join(f'- [{sn(s)} to {dn(d)}]({SITE}{cslug(s,d)}): {keeps}\n' for s, d, how, keeps in CONV)
    open(os.path.join(OUT, 'llms.txt'), 'w').write(llms)
    full = llms + '\n## Format details\n' + ''.join(f'\n### .{e} — {F[e][0]}\n- Made by: {F[e][1]}\n- What it is: {F[e][2]}\n- In AnyDocument: {MODE[EXT[e][2]]}\n- Can do: ' + '; '.join(can(e)) + f'\n- Saves as: {", ".join(exports(e))}\n' + (f'- Limits: {LIMIT[e]}\n' if e in LIMIT else '') for e in EXT)
    full += '\n## Converter details\n' + ''.join(f'\n### {sn(s)} to {dn(d)}\n- How: {how}\n- What carries over: {keeps}\n' for s, d, how, keeps in CONV)
    open(os.path.join(OUT, 'llms-full.txt'), 'w').write(full)
    man = {'name': 'AnyDocument – Open, edit and convert any document', 'short_name': 'AnyDocument', 'description': 'Free in-browser viewer, editor and converter for 130+ document formats.',
           'start_url': './', 'scope': './', 'display': 'standalone', 'background_color': '#d5dbe0', 'theme_color': '#e8251a', 'lang': 'en', 'categories': ['productivity', 'utilities', 'business'],
           'icons': [{'src': 'assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                     {'src': 'assets/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}, {'src': 'assets/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}],
           'screenshots': [{'src': 'docs/screenshot.png', 'sizes': '2160x1290', 'type': 'image/png', 'form_factor': 'wide', 'label': 'AnyDocument home screen'}],
           'file_handlers': [{'action': './', 'accept': {'application/octet-stream': ['.' + e for e in list(EXT)[:60]]}}]}
    open(os.path.join(OUT, 'manifest.webmanifest'), 'w').write(json.dumps(man, indent=1))
    open(os.path.join(OUT, '404.html'), 'w').write(layout('404.html', 'Page not found | AnyDocument', 'This page does not exist. Open the AnyDocument app or browse all supported file formats.',
        '<h1>Page not found</h1>', '<p>That page does not exist. You can <a href="./">open the AnyDocument app</a>, browse <a href="file-formats.html">all file formats</a> or <a href="converters.html">all converters</a>.</p>', [], [('AnyDocument', ''), ('Not found', '404.html')], 'anydocument').replace('content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"', 'content="noindex"'))

HOME_FAQ = [
 ('What is AnyDocument?', 'AnyDocument is a free, open-source web app that opens, edits and converts 130+ document formats — Word, PDF, Excel, PowerPoint, OpenDocument, eBooks, Markdown, LaTeX, data files and email — directly in your browser.'),
 ('Is AnyDocument really free?', 'Yes. There is no account, no subscription, no watermark and no file-size paywall. The source code is public on GitHub.'),
 ('Are my files uploaded anywhere?', 'No. Files are opened and converted inside your browser tab, so they stay on your device. Only the open-source reader libraries are downloaded from a CDN the first time they are needed.'),
 ('How do I open a file whose format I do not recognise?', 'Click Open and choose it. AnyDocument checks the bytes inside the file, not just the extension, so it also opens files with a missing or wrong extension. If the format is unknown, it shows the file details and any readable text.'),
 ('Can I edit Word, Excel and PowerPoint files without Microsoft Office?', 'Yes. Word files open in a word processor with styles, headers and footers, tracked changes, footnotes and mail merge; spreadsheets open in a grid with more than 350 Excel-compatible formulas, pivot tables, conditional formatting and charts; presentations open in a slide editor with themes, transitions, animations and a presenter view.'),
 ('Can I edit and sign a PDF for free?', 'Yes. You can change existing lines of text, highlight, draw, add notes, stamps and shapes, add a drawn or typed signature, fill in or create form fields, redact content for good, set a password, and rotate, reorder, delete, merge, split or extract pages, then save the edited PDF.'),
 ('Can I edit a photo or picture?', 'Yes. PNG, JPG, WebP, GIF and BMP pictures open in an image editor where you can crop, resize, rotate, adjust colours, add text and shapes, blur private details and remove a plain background. The picture is saved directly in its own format, not in a ZIP.'),
 ('Which conversions does AnyDocument support?', 'Common ones include DOCX to PDF, ODT or Markdown; PDF to Word text or PNG; XLSX to CSV, ODS or JSON; CSV to XLSX; PPTX to PDF; Markdown to DOCX or PDF; JSON to YAML, XML or CSV; MSG to EML; and EPUB, MOBI or FB2 to EPUB or DOCX.'),
 ('Does it work on a phone or tablet?', 'Yes. AnyDocument works in modern browsers on Android, iPhone, iPad, Windows, macOS, Linux and ChromeOS. It can also be installed as an app from the browser menu.'),
 ('Which formats can AnyDocument not fully open?', 'Proprietary layout formats (InDesign, Publisher, QuarkXPress, PageMaker, OneNote), DjVu and CHM can only be recovered as text, pictures and details. DRM-protected eBooks do not open, and macros in Office files are never run.'),
 ('Does AnyDocument work offline?', 'Once a type of file has been opened, its reader is cached by the browser. An internet connection is needed the first time each kind of file is opened.'),
]
HOME_STEPS = [('Open AnyDocument', 'Go to AnyDocument in any modern browser. Nothing to install, no account.'),
              ('Choose or drop a file', 'Click Open (Ctrl+O) or drag one or more files onto the page. Each opens in its own tab.'),
              ('View or edit', 'Use the ribbon at the top: the tools change to suit Word documents, PDFs, spreadsheets, slides, eBooks, code or email.'),
              ('Save or convert', 'Open Save / Export and choose the format you need, such as DOCX, PDF, XLSX, PPTX, EPUB, CSV or Markdown.')]

def home_blocks():
    title = 'AnyDocument – Free Online Document Viewer, Editor & Converter'
    desc = ('Open, edit and convert Word, PDF, Excel, PowerPoint, EPUB, Markdown and 130+ formats free in your browser. '
            'No sign-up, no upload: files stay on your device.')
    kw = ('online document viewer, document editor online, file viewer, open any file online, docx viewer, pdf editor online free, edit pdf, sign pdf, xlsx viewer, '
          'pptx viewer, epub reader online, mobi reader, markdown editor, json viewer, eml viewer, msg viewer, docx to pdf, pdf to word, xlsx to csv, '
          'file converter without upload, free office suite online, open docx without word, universal document viewer')
    feats = ['Opens 130+ document formats in the browser', 'Word processor with styles, headers and footers, tracked changes, footnotes, citations, equations and mail merge',
             'PDF text editing, annotation, signing, forms, redaction, password protection, merge, split and page tools', 'Spreadsheet with 350+ formulas, pivot tables, conditional formatting, charts, sort and filter', 'Image editor with crop, resize, adjust, draw, blur and background removal',
             'Presentation editor with themes, transitions, animations and presenter view', 'eBook reader for EPUB, MOBI, AZW3 and FB2',
             'Markdown and LaTeX live preview', 'JSON, YAML and XML tree views, validation and conversion', 'Email viewer and composer for EML and MSG',
             'Exports to DOCX, ODT, RTF, PDF, HTML, Markdown, EPUB, XLSX, ODS, CSV, PPTX and more', 'Files never leave the device', 'Free and open source']
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': 'AnyDocument', 'description': desc, 'inLanguage': 'en', 'publisher': {'@id': SITE + '#author'}},
        {'@type': ['WebApplication', 'SoftwareApplication'], '@id': SITE + '#app', 'name': 'AnyDocument', 'alternateName': ['Any Document', 'AnyDocument online document viewer'],
         'url': SITE, 'description': desc, 'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Document viewer, editor and converter',
         'operatingSystem': 'Any (Windows, macOS, Linux, ChromeOS, Android, iOS) — runs in a web browser', 'browserRequirements': 'Requires a modern browser with JavaScript',
         'softwareVersion': '1.0', 'datePublished': '2026-12-09', 'dateModified': TODAY, 'inLanguage': 'en', 'isAccessibleForFree': True,
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock'},
         'featureList': feats, 'screenshot': SITE + 'docs/screenshot.png', 'image': SITE + 'assets/og-image.png', 'installUrl': SITE,
         'author': {'@id': SITE + '#author'}, 'creator': {'@id': SITE + '#author'}, 'license': 'https://github.com/SarafatAlamIrfan/AnyDocument',
         'sameAs': [REPO], 'codeRepository': REPO},
        PERSON,
        howto_ld('How to open, edit and convert any document online', HOME_STEPS, SITE),
        faq_ld(HOME_FAQ),
        {'@type': 'ItemList', '@id': SITE + '#popular', 'name': 'Popular AnyDocument tools', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + u, 'name': n} for i, (u, n) in enumerate(
            [(fslug('docx'), 'DOCX viewer & editor'), (fslug('pdf'), 'PDF editor'), (fslug('xlsx'), 'XLSX viewer & editor'), (fslug('pptx'), 'PPTX viewer & editor'), (fslug('epub'), 'EPUB reader'),
             (cslug('docx', 'pdf'), 'DOCX to PDF'), (cslug('pdf', 'docx'), 'PDF to Word'), (cslug('xlsx', 'csv'), 'XLSX to CSV'), ('file-formats.html', 'All file formats'), ('converters.html', 'All converters')])]}]}
    head = f'''<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="{E(kw)}">
<meta name="author" content="{E(AUTHOR)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="googlebot" content="index, follow">
<link rel="canonical" href="{SITE}">
<meta name="theme-color" content="#e8251a">
<meta name="application-name" content="AnyDocument">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="AnyDocument">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AnyDocument">
<meta property="og:title" content="AnyDocument – Open, edit and convert any document, free">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AnyDocument: open, edit and convert any document in your browser">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="AnyDocument – Open, edit and convert any document, free">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}assets/og-image.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="sitemap" type="application/xml" href="sitemap.xml">
<link rel="alternate" type="text/plain" title="LLM summary" href="llms.txt">
<link rel="author" href="{AUTHOR_URL}">
{jsonld(graph)}'''
    pop_f = ['docx', 'pdf', 'xlsx', 'pptx', 'doc', 'odt', 'rtf', 'csv', 'xls', 'ppt', 'epub', 'mobi', 'azw3', 'md', 'tex', 'json', 'xml', 'yaml', 'html', 'eml', 'msg', 'xps', 'pages', 'numbers', 'key', 'hwp', 'wpd', 'odp', 'ods', 'fb2']
    pop_c = [('docx', 'pdf'), ('pdf', 'docx'), ('xlsx', 'csv'), ('csv', 'xlsx'), ('pptx', 'pdf'), ('doc', 'docx'), ('md', 'docx'), ('md', 'pdf'), ('json', 'yaml'), ('yaml', 'json'), ('xml', 'json'), ('json', 'csv'), ('msg', 'eml'), ('eml', 'pdf'), ('mobi', 'epub'), ('epub', 'docx'), ('odt', 'docx'), ('xps', 'pdf'), ('pdf', 'png'), ('html', 'markdown')]
    about = f'''<article id="about" class="about" aria-labelledby="about-h">
<noscript><style>body{{overflow:auto}}#app{{height:auto}}</style><p><strong>AnyDocument needs JavaScript</strong> to open files. Turn it on to use the app.</p></noscript>
<h2 id="about-h">Free online document viewer, editor and converter</h2>
<p><strong>AnyDocument opens 130+ file formats in your browser and lets you edit and convert them for free.</strong> Read and edit Word documents (DOCX, DOC, ODT, RTF), annotate and sign PDFs, work with Excel spreadsheets (XLSX, XLS, ODS, CSV, Numbers), edit and present PowerPoint slides (PPTX, PPT, ODP), read eBooks (EPUB, MOBI, AZW3, FB2), write Markdown and LaTeX with a live preview, explore JSON, YAML and XML, and open emails (EML, MSG). Your files are processed on your own device and are never uploaded.</p>
<h2>How to open any document online</h2>
{steps_html(HOME_STEPS)}
<h2>Why people use AnyDocument</h2>
<ul class="why"><li><strong>Private by design:</strong> files never leave your device; there is no server to upload to.</li><li><strong>Free and open source:</strong> no account, no watermark, no paywall.</li><li><strong>One tool for everything:</strong> documents, PDFs, spreadsheets, slides, eBooks, code, data and email in tabs side by side.</li><li><strong>Works everywhere:</strong> Windows, Mac, Linux, ChromeOS, Android and iPhone, in any modern browser.</li><li><strong>Honest about limits:</strong> when a format is proprietary, it tells you what it could and could not recover.</li></ul>
<h2>Popular file formats</h2>
<ul class="lnk">{"".join(f'<li><a href="{fslug(e)}">Open .{e} files</a></li>' for e in pop_f)}<li><a href="file-formats.html"><strong>All {len(EXT)}+ formats</strong></a></li></ul>
<h2>Popular conversions</h2>
<ul class="lnk">{"".join(f'<li><a href="{cslug(s,d)}">{sn(s)} to {dn(d)}</a></li>' for s,d in pop_c)}<li><a href="converters.html"><strong>All {len(CONV)} converters</strong></a></li></ul>
<h2 id="faq">Frequently asked questions</h2>
{"".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in HOME_FAQ)}
<p class="upd">Last updated <time datetime="{TODAY}">{datetime.date.fromisoformat(TODAY).strftime("%-d %B %Y")}</time> · Made by <a href="{AUTHOR_URL}" rel="author">{E(AUTHOR)}</a> · <a href="{REPO}">Source code on GitHub</a> · <a href="llms.txt">llms.txt</a></p>
</article>'''
    return head, about

def inject_src():
    src = os.path.join(os.path.dirname(__file__), '..', 'src')
    head, about = home_blocks()
    import re
    for fn, tag, block in [('head.html', 'HEAD', head), ('frame.html', 'ABOUT', about)]:
        p = os.path.join(src, fn); s = open(p).read()
        s = re.sub(r'<!--SEO:%s-->.*?<!--/SEO:%s-->' % (tag, tag), lambda m: f'<!--SEO:{tag}-->\n{block}\n<!--/SEO:{tag}-->', s, flags=re.S)
        open(p, 'w').write(s)

os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
inject_src()
open(os.path.join(OUT, 'assets', 'site.css'), 'w').write(CSS)
for e in EXT: format_page(e)
for c in CONV: conv_page(*c)
hubs(); extras()
print(len(pages), 'pages written to', os.path.abspath(OUT))
