"""Build data/errors.json and data/errors.csv from the audit's error cards (local source folder given as argv[1])."""
import json, csv, sys, re, pathlib
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parent.parent / 'data'
KIND = {
 'wrongYear': 'Year in brackets is not the comment\'s',
 'replacedComment': 'Cites a comment after it was replaced, without saying so',
 'subjectOfAnother': 'Subject named is another comment\'s',
 'wrongSubject': 'Subject named does not fit the comment',
 'noSuchParagraph': 'Paragraph cited does not exist',
 'wrongParagraph': 'Paragraph cited says something else',
 'quoteOtherComment': 'Words quoted are in another comment',
 'quoteElsewhere': 'Words quoted are not in the paragraph cited',
 'brokenIbid': '"Ibid." points to the wrong comment',
 'noSuchComment': 'Comment cited does not exist',
 'nameSymbolMismatch': 'Name and number of the comment do not match',
}
CORPUS = {'all': 'Jurisprudence and general comments (UN-HRDB)', 'uhri': 'Concluding observations, UPR, Special Procedures (UHRI+)'}
CHECKED = {'ok': 'official text', 'scanned': 'official text (scanned PDF)', 'missing': 'database text (no official copy found)', 'not read': 'database text (official copy not read)'}
def clean(s): return re.sub(r'\[\[fn:\d+\]\]', '', s or '').strip()
rows = []
for part in ('all', 'uhri'):
    for c in json.load(open(SRC / 'data' / part / 'error_cards.json', encoding='utf-8')):
        if c['verdict'] not in ('confirmed', 'same defect', 'database only'): continue
        off = c.get('official') or {}
        excerpt = clean(off.get('text') if off.get('state') in ('ok', 'scanned') and off.get('text') else c.get('unit'))
        rows.append({
            'id': c['id'], 'corpus': CORPUS[part], 'status': 'copy of the database only' if c['verdict'] == 'database only' else c['verdict'], 'kind': c['kind'], 'problem_type': KIND.get(c['kind'], c['kind']),
            'citing_body': c.get('cbody'), 'document': c['sig'], 'title': c.get('title') or '', 'year': c.get('year') or (c.get('date') or '')[:4],
            'country': c.get('country') or '', 'voice': c.get('voice'), 'section': c.get('section') or '',
            'paragraph': c.get('para') or '', 'footnote': c.get('fn'), 'where': c.get('where'),
            'citation': ((c.get('pin') or '') + ' ' + (c.get('span') or '')).strip(),
            'cited_body': c.get('body'), 'cited_comment': c.get('num'), 'cited_paragraphs': c.get('paras') or [],
            'problem': c.get('reason') or c.get('note') or '', 'checked_against': CHECKED.get(off.get('state'), 'database text'),
            'excerpt': excerpt[:900], 'official_pdf': c.get('pdf') or '', 'unhrdb': c.get('hrdb') or '', 'juris': c.get('juris') or '',
        })
FIRST = ['CCPR/C/116/D/2324/2013', 'CCPR/C/144/D/3622/2019']  # Mellet v. Ireland, E.B. v. Ireland: the same misattribution
rows.sort(key=lambda r: (r['document'] not in FIRST, FIRST.index(r['document']) if r['document'] in FIRST else 0,
                         not r['corpus'].startswith('Jurisprudence'), r['status'] == 'copy of the database only',
                         r['citing_body'] or '', str(r['year']), r['document']))
OUT.mkdir(exist_ok=True)
json.dump(rows, open(OUT / 'errors.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(OUT / 'errors.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
    for r in rows: w.writerow({**r, 'cited_paragraphs': ';'.join(map(str, r['cited_paragraphs']))})
from collections import Counter
print(len(rows), Counter((r['corpus'][:9], r['status']) for r in rows))
