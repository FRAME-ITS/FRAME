"""Main FRAME landing page: navigation links (found by the review of the guides, 2026-12-04).

The cell "Create Your Own Architecture" (hyperlink object "User Architecture Template : …") opened the National Body
Landing Page instead of the New Architecture Subset Landing Page (already so in release 5.2). The Truckparking link still
carried the old diagram name "00_Truckparking Landing Page" (the diagram is "00_SSTP Landing Page").

usage: python tools/fixes/2026-12-04_landing_page_links.py model.qea report.md [--apply]
"""
import sys, sqlite3
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
log = []
pkg = c.execute("select Package_ID from t_package where Name='European Intelligent Transport Systems Framework Architecture'").fetchone()[0]
main = c.execute('select Diagram_ID from t_diagram where Package_ID=?', (pkg,)).fetchone()[0]
dg = lambda n: c.execute('select Diagram_ID from t_diagram where Name=?', (n,)).fetchone()[0]
links = {r['Name']: r for r in c.execute("""select o.Object_ID, o.Name, o.PDATA1 from t_diagramobjects x join t_object o on o.Object_ID=x.Object_ID
                                             where x.Diagram_ID=? and o.Object_Type='Text' and o.NType=0 and o.Name is not null""", (main,))}
def relink(old, new_name, target):
    r = links.get(old)
    if not r: log.append(f'- not found (already fixed?): {old}'); return
    c.execute('update t_object set Name=?, Note=?, PDATA1=? where Object_ID=?', (new_name, new_name, str(dg(target)), r['Object_ID']))
    log.append(f'- "{old}" (→ diagram {r["PDATA1"]}) becomes "{new_name}" (→ {target})')
relink('User Architecture Template :National Body Landing Page', 'User Architecture Template : New Architecture Subset Landing Page', 'New Architecture Subset Landing Page')
relink('Truckparking Reference Architecture : 00_Truckparking Landing Page', 'Truckparking Reference Architecture (SSTP) : 00_SSTP Landing Page', '00_SSTP Landing Page')
log.append('\nThe National Body Reference Architecture has no link on the main landing page; adding one needs a box in the diagram layout (to be done in EA).')
open(rep, 'w', encoding='utf-8').write('# Main landing page links (2026-12-04)\n\nScript: `tools/fixes/2026-12-04_landing_page_links.py`.\n\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
if APPLY: c.commit()
