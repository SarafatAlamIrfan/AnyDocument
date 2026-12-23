# AnyDocument — QA report

Release QA, December 2026. Covers the app (`index.html`), the 179 landing pages, and deployment config.

## Editor release, 24 December 2026

The word processor, spreadsheet, presentation, PDF, image, Markdown/code and eBook editors were rebuilt. Automated browser tests drive each editor, save the file, then check it with independent tools (python-docx, openpyxl, python-pptx, pikepdf, pypdf, qpdf, Poppler, LibreOffice).

| Editor | Checks | Result |
|---|---|---|
| Formula engine | 119 | Pass |
| Word processor | 60 | Pass |
| Spreadsheet | 73 | Pass |
| Presentations | 29 | Pass |
| PDF (text editing, marks, forms, redaction, rotation, bookmarks, passwords) | 26, plus 6 encryption variants | Pass |
| Image editor | 39 | Pass |
| Markdown, code, eBook | 16 | Pass |
| All sample formats, every export | 29 files | Pass |
| Script injection files | 12 | All blocked |
| Security policy (CSP) | Documents, sheets, slides, PDFs, pictures | 0 violations |
| Landing pages, desktop and phone | 181 | 0 problems |

## Scope and method (first release)

| Area | What was tested | Result |
|---|---|---|
| Formats | 29 reference files plus 60 generated files (all Office/OpenDocument variants, templates, eBooks, mail, data, code, images, subtitles, calendars, contacts, PostScript) opened and **every export run** | All pass |
| Converter pages | Each of the 50 `*-to-*-converter.html` claims checked against the formats the app can actually export | 50/50 true (after fixes) |
| Negative tests | Empty files, random-byte DOCX/PDF/XLSX, unknown extensions, UTF-16 text, CSV with quotes/newlines/emoji, odd filenames `weird name (1) ünï#.png` | Graceful, plain-language errors |
| Scale | 19 MB CSV (1M cells), 11 MB text file | Open in ~3.5 s, UI stays responsive |
| Security | Script/handler injection via MD, HTML, SVG, EML, RTF, CSV, DOCX, ODT, PPTX, XLSX, EPUB; CSS injection; `javascript:` links | 11/11 blocked |
| Interaction | Templates, formulas, find/replace, undo/redo, slideshow, unsaved-change prompt, `beforeunload` guard, drag-and-drop, 25 open tabs, keyboard tab navigation | All pass |
| SEO | Titles, descriptions, canonicals, OG/Twitter, JSON-LD, internal links, orphans, sitemap, robots, manifest | 0 errors |
| Pages | All 181 HTML pages loaded on desktop and mobile (320/375/414 px) | 0 JS errors, 0 failed requests, 0 horizontal overflow |
| Accessibility | axe-core 4 (WCAG 2.2 AA + best practice), light and dark | 0 violations in app UI |
| Performance | Throttled mobile (slow 4G, 4× CPU) | Landing LCP 0.5 s, app LCP ≈1.2–1.5 s with compression, CLS 0 |
| Production headers | Full format/export suite run under the `vercel.json` CSP | 0 CSP violations |

## Bugs found and fixed

| # | Severity | Bug | Fix |
|---|---|---|---|
| 1 | High (security) | EPUB chapters ran inline event handlers (`onerror`) in the app origin | All rich and eBook HTML now sanitized on load |
| 2 | High (security) | `<style>` in Markdown restyled the whole app (could hide every button) | Markdown preview forbids `style/link/meta/base/form`; document CSS in editors/readers is scoped to the document |
| 3 | High | In some embedded viewers, images other than PNG/JPG/WebP/GIF downloaded as `.zip`; zips were built before even trying | Save tries the real file first; images the viewer refuses are converted to PNG; only non-image formats fall back to `.zip`, labelled in the Save menu |
| 4 | Medium | Editing a JPG/WebP and pressing Save produced a PNG | Default save keeps the source format; "Original file, unedited" labelled clearly |
| 5 | Medium | Markdown export of Word files contained hundreds of KB of CSS | Turndown drops `style/script` |
| 6 | Medium | `.ini`/`.toml` opened as JSON, `.svg/.rss/.opml/.plist/.jsonl` as plain XML/JSON (SVG lost its image preview) | Known text extensions now win over content sniffing |
| 7 | Medium | `.rst` files crashed (missing CodeMirror overlay add-on) | `overlay.js` and `multiplex.js` loaded |
| 8 | Medium | HTML→DOCX and SVG→PNG converter pages promised exports that did not exist | Added DOCX/ODT/PDF export for web pages and PNG export for SVG |
| 9 | Low | Slideshow stayed full-screen on top after opening another file | Show closes when the active tab changes |
| 10 | Low | Corrupt files showed raw library errors with developer URLs | Plain-language messages |
| 11 | Low (a11y) | Accent red 4.45:1 and muted text 4.2:1 contrast | Accent `#d61f15` (5.2:1), muted `#4a545e`, separate dark-mode accent text colour |
| 12 | Low (a11y) | Document tabs not keyboard-reachable; invalid ARIA tabs | Proper tablist, roving focus, ←/→/Home/End, Delete to close |
| 13 | Low (a11y) | Drop zone accessible name ≠ visible text; empty spreadsheet header cells | Fixed |
| 14 | Low (SEO) | 132 meta descriptions over 160 chars; awkward "Recover … PUB" wording | All ≤158 chars, rewritten |
| 15 | Low (UI) | Landing-page header wrapped/overflowed on phones ≤375 px; drop-zone caption overlapped art | Responsive header and drop zone |

## Dependencies

* Upgraded: DOMPurify 3.1.6 → **3.5.1** (sanitizer bypass fixes), js-yaml 4.1.0 → **4.1.1** (prototype-pollution fix), Turndown 7.2.0 → 7.2.5.
* PDF.js 3.11.174 runs with `isEvalSupported:false`, which mitigates CVE-2024-4367.
* **Known residual risk:** SheetJS 0.18.5 (the last version on npm/jsDelivr) has CVE-2023-30533 and CVE-2024-22363, fixed in 0.20.x, which SheetJS only publishes on `cdn.sheetjs.com`. Impact is limited to the user's own tab when opening a crafted spreadsheet. To close it, vendor `xlsx.full.min.js` 0.20.3 into this repo and point `LIBS.xlsx` in `src/core.js` at it.

## Deployment

`vercel.json` adds a Content-Security-Policy, `nosniff`, Referrer-Policy, Permissions-Policy, COOP and frame protection, plus cache rules (HTML revalidates, assets cached for a week).

## Not verifiable here

No sample files were available for WordPerfect (`.wpd`), Hangul (`.hwp`), Outlook (`.msg`) or real Apple iWork packages, so those readers were code-reviewed only.
