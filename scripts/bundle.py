"""Package the writing source for manual transfer; never submit or sync it."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
sources = sorted(root.glob('*.tex')) + [root / 'references.bib']
for folder in ('sections', 'methods', 'appendices', 'figures'):
    sources += sorted(p for p in (root / folder).rglob('*') if p.is_file())
destination = root / 'dist' / 'ztautau-paper-source.zip'
destination.parent.mkdir(exist_ok=True)
with ZipFile(destination, 'w', ZIP_DEFLATED) as archive:
    for source in sources:
        archive.write(source, source.relative_to(root))
    for name in ('main', 'nature'):
        source = root / 'build' / f'{name}.bbl'
        if not source.is_file():
            raise FileNotFoundError(f'Run make all first: {source}')
        archive.write(source, f'{name}.bbl')
print(f'{destination}\nWriting scaffold only; review placeholders before submission.')
