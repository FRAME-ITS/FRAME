"""Text errors in the FRAME Repository found by the review of the website (2026-12-05).

- Functional Area F1: "Provide Electronic Payment Facilties" -> "Facilities".
- F3.1.1.14 Manage Urban Traffic Data: points (1) and (4) of the description were copied from the inter-urban
  function F3.1.2.16 ("store of Inter-urban Traffic Data", "inter-urban road network static data").
- F3.1.1, F3.1.2, F3.1.1.5: "the facilities needed manage / control traffic" -> "needed to manage / to control".

usage: python tools/fixes/2026-12-05_text_fixes.py model.qea report.md [--apply]
"""
import sys, sqlite3
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
log = []
def rename(old, new):
    n = c.execute('update t_object set Name=? where Name=?', (new, old)).rowcount
    log.append(f'- element "{old}" → "{new}" ({n}×)' if n else f'- not found (already fixed?): {old}')
def note(name_like, old, new):
    for r in c.execute('select Object_ID, Name, Note from t_object where Name like ?', (name_like,)).fetchall():
        if r['Note'] and old in r['Note']:
            c.execute('update t_object set Note=? where Object_ID=?', (r['Note'].replace(old, new), r['Object_ID']))
            log.append(f'- {r["Name"]}: "{old.strip()}" → "{new.strip()}"')
rename('Functional Area F1 - Provide Electronic Payment Facilties', 'Functional Area F1 - Provide Electronic Payment Facilities')
n = c.execute("update t_package set Name=replace(Name,'Facilties','Facilities') where Name like '%Facilties%'").rowcount
n += c.execute("update t_diagram set Name=replace(Name,'Facilties','Facilities') where Name like '%Facilties%'").rowcount
if n: log.append(f'- package / diagram names "Facilties" → "Facilities" ({n}×)')
note('F3.1.1.14 %', 'manage the store of Inter-urban Traffic Data', 'manage the store of Urban Traffic Data')
note('F3.1.1.14 %', 'using the inter-urban road network static data', 'using the urban road network static data')
for n in ('F3.1.1 %', 'F3.1.2 %'):
    note(n, 'the facilities needed manage traffic', 'the facilities needed to manage traffic')
note('F3.1.1.5 %', 'the facilities needed control traffic', 'the facilities needed to control traffic')
open(rep, 'w', encoding='utf-8').write('# Text fixes from the website review (2026-12-05)\n\nScript: `tools/fixes/2026-12-05_text_fixes.py`.\n\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
if APPLY: c.commit()
