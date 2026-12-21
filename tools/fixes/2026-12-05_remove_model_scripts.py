"""Remove the EA scripts stored in the model (Scripting window, groups saved in the .qea).

None of them is current (review 2026-12-05):
- "Duplication Script" / Element Name and Prefix Duplication: looks for the old stereotypes (FunctionalArea,
  HighLevelFunction, Data_Flow, TDFLL ...), finds nothing in the FRAME Repository and renames elements
  interactively; the duplicate check is now done read-only by tools/check.py.
- "Stereotyp change Script" / Change FRAME Stereotyp, "Test" / New script: empty EA templates.
- "FRAME_Scripts" / RunScript: test handler showing a "Test" message box.
- "Frame Next" (4 scripts): one-off stereotype migrations of FRAME Next (FRAME_Fuctional_Area, element OUT->IN,
  connector Componentof->componentof) with nothing left to migrate; "Single Stereotype Update/Delete" blanks the
  stereotype of the selected element without asking.
The scripts stay in the history (earlier model versions). EA's script debugger settings (category
"ScriptDebugging") are kept. Scripts of the installed MDG technologies and of EA are not in the model.

usage: python tools/fixes/2026-12-05_remove_model_scripts.py model.qea report.md [--apply]
"""
import re, sys, sqlite3
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
GROUP, SCRIPT = '3955A83E-9E54-4810-8053-FACC68CD4782', '605A62F7-BCD0-4845-A8D0-7DC45B4D2E3F'   # EA categories
c = sqlite3.connect(path)
groups = {g: (cast or '') for g, cast in c.execute('select ScriptName, cast(Script as text) from t_script where ScriptCategory=?', (GROUP,))}
log = []
for sid, grp, notes in c.execute('select ScriptID, ScriptAuthor, Notes from t_script where ScriptCategory=? order by ScriptID', (SCRIPT,)).fetchall():
    m = re.search(r'Name="([^"]+)"', notes or ''); l = re.search(r'Language="([^"]+)"', notes or '')
    log.append(f'- script "{m.group(1) if m else sid}" ({l.group(1) if l else "?"}) in group "{groups.get(grp, grp)}"')
ns = c.execute('delete from t_script where ScriptCategory=?', (SCRIPT,)).rowcount
ng = c.execute('delete from t_script where ScriptCategory=?', (GROUP,)).rowcount
log.append(f'\nRemoved: {ns} scripts, {ng} groups ({", ".join(sorted(groups.values()))}).')
kept = c.execute("select count(*) from t_script").fetchone()[0]
log.append(f'Kept: {kept} rows (script debugger settings).')
open(rep, 'w', encoding='utf-8').write('# Removal of the EA scripts stored in the model (2026-12-05)\n\n'
    'Script: `tools/fixes/2026-12-05_remove_model_scripts.py`. Reasons: see the script.\n\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
if APPLY: c.commit()
