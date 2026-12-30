"""Create the small edition and catch broken font references before publication."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import fitz

folder = Path('pdf')
original = folder / 'Karina-Yang-Portfolio.pdf'
target = folder / 'Karina-Yang-Portfolio-Compact.pdf'

def extract(path):
    result = subprocess.run(['pdftotext', str(path), '-'], capture_output=True, check=True)
    if result.stderr:
        raise ValueError(result.stderr.decode()[:500])
    return result.stdout

with TemporaryDirectory(dir=folder) as tmp:
    candidate = Path(tmp) / target.name
    with fitz.open(original) as source:
        source.rewrite_images(dpi_threshold=210, dpi_target=165, quality=88)
        # Higher garbage levels can invalidate font references after image rewriting.
        source.save(candidate, garbage=1, deflate=True)
    if extract(original) != extract(candidate):
        raise ValueError('Poppler text differs after compression')
    with fitz.open(original) as full, fitz.open(candidate) as compact:
        if len(full) != len(compact) or full.get_toc() != compact.get_toc():
            raise ValueError('Page count or bookmarks changed')
        for i, page in enumerate(compact):
            ref = full[i]
            if page.get_text() != ref.get_text() or len(page.get_links()) != len(ref.get_links()):
                raise ValueError(f'Text or links changed on page {i+1}')
            page.get_pixmap(matrix=fitz.Matrix(.5,.5))
    candidate.replace(target)
