# Karina Keming Yang · Field Notes

The public portfolio is served from the root of main at https://kyky436.github.io/.

Edit projects.json for case studies and filter tags, media.json for image credits and captions, and home.template for the introduction. Use only cleared files in assets. Never put review-only materials in this repository.

Run `make` to regenerate the website, the A4 portfolio with linked contents, and all individual case PDFs. The PDF renderer needs Python 3, Playwright, PyMuPDF, Chromium on PATH, and a Chinese font such as Noto Sans CJK. It uses an ephemeral local server. The download buttons serve the checked-in files so the site works on static hosting.

Before pushing to main, check the rendered PDFs and page links. Publish the generated HTML and pdf/ alongside any source changes.
