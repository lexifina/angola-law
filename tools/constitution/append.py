"""Recreate constituicao/notes.json: the Diário da República's amendment notes for each provision.

    python -X utf8 tools/constitution/append.py <dr-2021.txt>

<dr-2021.txt> is the text layer of Diário da República, I Série, n.º 154 (16 August 2021), the issue that publishes
Lei n.º 18/21 (Lei de Revisão Constitucional) and the republication of the Constitution it orders (art. 4.º).
Download the PDF from SOURCE and write its text layer to a file, page by page, with any PDF text extractor
(for example `pdftotext -layout` or the pypdf package); the script itself uses only the standard library.

In the republication, each provision that Lei n.º 18/21 changed carries a footnote: "Alterado pelo artigo 1.º",
"Aditado pelo artigo 2.º" or "Revogado pelo artigo 3.º da Lei n.º 18/21 ...". The script reads every footnote
(number and text) and the place its marker stands: after an article heading ("ARTIGO 14.º 1") or after a
"[Revogado]" paragraph (e.g. 2. "[Revogado].15"). It writes constituicao/notes.json with one note per footnote,
quoting it, and a "repealed" status entry for each provision the footnotes mark Revogado, and adds one line about
notes.json to constituicao/README.md. It prints "N/N" for footnotes placed.

The commit is credited to Lei n.º 18/21 (author date noon in Luanda on 2021-08-16), Kind: documentation.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ('https://plataformacipra.gov.ao/public/ficheiros/arquivos/'
          'Gov_AngolaConstitui%C3%A7%C3%A3o190102230948141675284494.pdf')
SHA256 = '8911c2d518f0814abeab7262d168f3b53ba6f80343095bfe9fd287ea81d6c3a0'  # the PDF read on 2026-12-10
README_LINE = ('Amendment notes (the Diário da República\'s footnotes "Alterado / Aditado / Revogado pelo artigo … '
               'da Lei n.º 18/21", one per provision) and the provisions repealed: [notes.json](notes.json). '
               'Source PDF sha256 ' + SHA256 + '.')


def label(art, para=None, item=None):
    num, _, suffix = art.partition('-')
    s = 'Artigo %s.º%s' % (int(num), ('-' + suffix.upper()) if suffix else '')
    if para:
        s += ', n.º %s' % para
    if item:
        s += ', alínea %s)' % item
    return s


def parse(text):
    notes = {}
    for m in re.finditer(r'(?m)^(\d+) ((?:Alterad|Aditad|Revogad)[oa]s? pel[oa]s? [^\n]*\n[^\n]*)', text):
        notes[int(m.group(1))] = re.sub(r'\s+', ' ', re.sub(r' ?-\s*\n', '', m.group(2))).strip()
    where = {}
    for m in re.finditer(r'ARTIGO (\d+)\.º((?:-[A-Z])?) (\d+)\s*\n', text):
        where[int(m.group(3))] = (m.group(1) + m.group(2).lower(), None, None)
    for m in re.finditer(r'\[Revogado\][.;]?(\d+)', text):
        before = text[:m.start()]
        art = list(re.finditer(r'ARTIGO (\d+)\.º((?:-[A-Z])?)', before))[-1]
        art_id = art.group(1) + art.group(2).lower()
        line = before.rsplit('\n', 1)[-1]
        para = re.match(r'^(\d+)\. $', line)
        item = re.match(r'^([a-z])\) $', line)
        para_no = para.group(1) if para else None
        if item:
            p = re.findall(r'(?m)^(\d+)\. ', before[art.end():])
            para_no = p[-1] if p else None
        where[int(m.group(1))] = (art_id, para_no, item.group(1) if item else None)
    return notes, where


def main():
    text = Path(sys.argv[1]).read_text(encoding='utf-8')
    notes, where = parse(text)
    placed = [n for n in sorted(notes) if n in where]
    print('%d/%d footnotes placed' % (len(placed), len(notes)))
    if len(placed) != len(notes):
        sys.exit(1)
    data = {'status': [], 'notes': []}
    for n in placed:
        prov = label(*where[n])
        data['notes'].append({'provision': prov, 'note': notes[n], 'source': SOURCE})
        if notes[n].startswith('Revogado'):
            data['status'].append({'provision': prov, 'state': 'repealed',
                                   'by': 'Lei n.º 18/21, de 16 de Agosto (Lei de Revisão Constitucional), artigo 3.º',
                                   'date': '2021-08-16', 'source': SOURCE})
    const = ROOT / 'constituicao'
    (const / 'notes.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8',
                                      newline='\n')
    readme = const / 'README.md'
    body = readme.read_text(encoding='utf-8')
    if README_LINE not in body:
        readme.write_text(body.rstrip('\n') + '\n\n' + README_LINE + '\n', encoding='utf-8', newline='\n')
    print('notes', len(data['notes']), 'repealed', len(data['status']))


if __name__ == '__main__':
    main()
