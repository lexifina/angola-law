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


if __name__ == '__main__' and '--art26' not in sys.argv:
    main()


# ---------------------------------------------------------------------------------------------------------------
# Reference texts named by Art. 26.º, n.º 2: the Universal Declaration of Human Rights and the African Charter on
# Human and Peoples' Rights.
#
#     python -X utf8 tools/constitution/append.py --art26
#
# Fetches each instrument from its official publisher and writes international/<name>/: README.md, preamble,
# one file per article and (Charter) estrutura.md with the Part and Chapter headings and the article each precedes.
# The UDHR is taken in English from un.org (Portuguese is not a United Nations official language); the Charter
# in Portuguese, an official language of the African Union, from the African Commission on Human and Peoples'
# Rights. Each article file is checked against the fetched page (whitespace normalised) and the files joined must
# equal the source text; the script prints "N/N match". Commit each instrument on its own: Kind: reference,
# author the adopting body, author date noon on the adoption day (UDHR 1948-12-10, clamped to 1970-01-01) or the
# entry-into-force day (Charter 1986-10-21).
# ---------------------------------------------------------------------------------------------------------------
import hashlib
import html as htmllib
import urllib.request

UDHR_URL = 'https://www.un.org/en/about-us/universal-declaration-of-human-rights'
ACHPR_URL = 'https://achpr.au.int/pt/charter/carta-africana-dos-direitos-humanos-e-dos-povos'
BLOCK = r'</?(?:p|div|br|h[1-6]|li|ul|ol|tr|td|th|table|section|article|header|footer|nav|span class="field)[^>]*>'


def page_text(raw):
    s = raw.decode('utf-8', 'replace')
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)
    s = re.sub(r'(?i)' + BLOCK, '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = htmllib.unescape(s).replace(' ', ' ')
    return '\n'.join(line.strip() for line in s.split('\n') if line.strip())


def fetch_raw(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def udhr_units(t):
    a = t.index('\nPreamble\n') + 1
    b = t.index('\nUniversal Declaration of Human Rights (UDHR)', a)
    body = t[a:b]
    parts = re.split(r'\n(?=Article \d+\n)', body)
    files = {'preambulo': '# Preamble\n\n' + '\n\n'.join(parts[0].split('\n')[1:]) + '\n'}
    for p in parts[1:]:
        head, _, txt = p.partition('\n')
        files['art-%03d' % int(head.split()[1])] = '# %s\n\n%s\n' % (head, '\n\n'.join(txt.split('\n')))
    return files, body


def achpr_units(t):
    a = t.index('PREAMBULO')
    b = t.index('\npt\nRatification Table', a)
    body = t[a:b]
    files, heads = {}, []
    parts = re.split(r'\n(?=Artigo \d+º\s*\n)', body)
    pre = parts[0].split('\n')
    files['preambulo'] = '# Preâmbulo\n\n' + '\n\n'.join(
        line for line in pre[1:] if not re.match(r'^(PARTE|Capítulo) ', line)) + '\n'
    pending = [line for line in pre[1:] if re.match(r'^(PARTE|Capítulo) ', line)]
    for p in parts[1:]:
        lines = p.split('\n')
        num = int(re.match(r'Artigo (\d+)º', lines[0]).group(1))
        for h in pending:
            heads.append('- %s (antes do artigo %dº)' % (h, num))
        txt = [line for line in lines[1:] if not re.match(r'^(PARTE|Capítulo) ', line)]
        pending = [line for line in lines[1:] if re.match(r'^(PARTE|Capítulo) ', line)]
        files['art-%03d' % num] = '# Artigo %dº\n\n%s\n' % (num, '\n\n'.join(txt))
    files['estrutura'] = '# Estrutura\n\n' + '\n'.join(heads) + '\n'
    return files, body


def check(files, body, order):
    src = norm(body)
    ok = 0
    joined = []
    for k in order:
        txt = files[k].split('\n', 1)[1]
        piece = norm(txt)
        ok += piece in src
        joined.append(piece)
    if ' '.join(joined) != norm(re.sub(r'(?m)^(Preamble|PREAMBULO|Article \d+|Artigo \d+º|PARTE .*|Capítulo .*)$', '',
                                       body)):
        return 0, len(order)
    return ok, len(order)


UDHR_README = """# Universal Declaration of Human Rights

Reference text named by the Constitution, Art. 26.º, n.º 2 ("Declaração Universal dos Direitos do Homem"):
fundamental-rights provisions are read in harmony with it. It is not Angolan legislation.

- Adopted by the United Nations General Assembly, resolution 217 A (III), Paris, 1948-12-10.
- Text: English, from the United Nations ({url}), retrieved {day}. Portuguese is not a United Nations official
  language.
- One file per unit: preamble (with the proclamation) and Articles 1-30.
- Source page sha256: {sha}
"""
ACHPR_README = """# African Charter on Human and Peoples' Rights (Carta Africana dos Direitos Humanos e dos Povos)

Reference text named by the Constitution, Art. 26.º, n.º 2 ("Carta Africana dos Direitos do Homem e dos Povos"):
fundamental-rights provisions are read in harmony with it. It is not Angolan legislation.

- Adopted by the Assembly of Heads of State and Government of the Organization of African Unity, Nairobi,
  1981-06-27; in force 1986-10-21. Angola: signed and ratified 1990-03-02, deposited 1990-10-09 (ratification
  table on the source page).
- Text: Portuguese (an official language of the African Union), from the African Commission on Human and Peoples'
  Rights ({url}), retrieved {day}.
- One file per unit: preamble, Articles 1-68, and estrutura.md with the Part and Chapter headings.
- Source page sha256: {sha}
"""


def art26():
    import datetime
    day = datetime.date.today().isoformat()
    out = {}
    for name, url, fn, readme in (('universal-declaration-of-human-rights', UDHR_URL, udhr_units, UDHR_README),
                                  ('african-charter-on-human-and-peoples-rights', ACHPR_URL, achpr_units,
                                   ACHPR_README)):
        raw = fetch_raw(url)
        files, body = fn(page_text(raw))
        order = ['preambulo'] + sorted(k for k in files if k.startswith('art-'))
        ok, n = check(files, body, order)
        print(name, '%d/%d match' % (ok, n))
        if ok != n:
            sys.exit(1)
        files['README'] = readme.format(url=url, day=day, sha=hashlib.sha256(raw).hexdigest())
        d = ROOT / 'international' / name
        d.mkdir(parents=True, exist_ok=True)
        for k, md in files.items():
            (d / (k + '.md')).write_text(md, encoding='utf-8', newline='\n')
        out[name] = len(files)
    print(out)


if __name__ == '__main__' and '--art26' in sys.argv:
    art26()
