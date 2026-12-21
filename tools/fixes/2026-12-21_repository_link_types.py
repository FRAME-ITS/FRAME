"""FRAME Repository: last links that break the conventions (found by the PR #95 review summary, 2026-12-21).

usage: python tools/fixes/2026-12-21_repository_link_types.py model.qea report.md [--apply]

Only links with both ends in the FRAME Repository; reference architectures are not touched.
  1. Low-Level Function «belongs to» User Need (69, User Needs 9.10.1.8-9 and 9.11.x)
     -> reversed and retyped: User Need «served by» Low-Level Function (deleted if that link already exists)
  2. User Need 5.3.1.2 (Incident Management) «served by» F1.1 Set up Contract (a high-level function of Electronic
     Payment; 5.3.1.2 is served by its F2.1.2.x / F5.11.7 low-level functions) -> deleted
  3. High-level flow mt.ptja_maintenance_information «served by» mt.ptja_data_transfer -> «component of» (part -> whole)
  4. Low-level flows fd.hgvd-implement_route, td.hgvd-route_request_response «component of» F9.4 (a function; both flows
     are «component of» their high-level flow and linked to F9.4.6 by IN/OUT) -> deleted
  5. Plain UML Aggregation between data flows -> «component of» part -> whole (low-level -> high-level; a sub-flow
     "x.y-..." -> its parent "x-..."; a flow -> the terminator flow "To/From ..."); deleted if it duplicates a
     «component of»; two links between top-level flows whose direction is not clear are left and reported
  6. Plain UML Association high-level function -> low-level function: deleted where the low-level function already
     has a «component of» parent (they duplicate the hierarchy drawn in diagrams)
  7. Diagram name "... Inter-urban Management Traffic Strategy" -> "... Inter-urban Traffic Management Strategy"
"""
import sys, sqlite3, re, uuid
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
pk = {r[0]: (r[1], r[2]) for r in c.execute('select Package_ID, Name, Parent_ID from t_package')}
def top(p):
    s = []
    while p in pk and pk[p][1] != 0: s.append(pk[p][0]); p = pk[p][1]
    return (list(reversed(s)) + [''])[0]
O = {r['Object_ID']: dict(name=(r['Name'] or '').strip(), st=r['Stereotype'] or '', top=top(r['Package_ID']))
     for r in c.execute('select Object_ID, Name, Stereotype, Package_ID from t_object')}
REPO = 'Frame Repository'
log = []

def xref_set(guid, desc):
    r = c.execute("select XrefID from t_xref where Client=? and Name='Stereotypes'", (guid,)).fetchone()
    if r: c.execute('update t_xref set Description=? where XrefID=?', (desc, r[0]))
    else:
        c.execute("insert into t_xref (XrefID, Name, Type, Visibility, Partition, Client, Description) values (?,?,?,?,?,?,?)",
                  ('{' + str(uuid.uuid4()).upper() + '}', 'Stereotypes', 'connector property', 'Public', '0', guid, desc))
def delete(k):
    c.execute('delete from t_diagramlinks where ConnectorID=?', (k['Connector_ID'],))
    c.execute('delete from t_xref where Client=?', (k['ea_guid'],))
    c.execute('delete from t_connectortag where ElementID=?', (k['Connector_ID'],))
    c.execute('delete from t_connector where Connector_ID=?', (k['Connector_ID'],))
def swap_geom(g):
    if not g: return g
    d = dict(re.findall(r'(SX|SY|EX|EY)=(-?\d+)', g))
    if not d: return g
    r = {'SX': d.get('EX', '0'), 'SY': d.get('EY', '0'), 'EX': d.get('SX', '0'), 'EY': d.get('SY', '0')}
    g = re.sub(r'\b(SX|SY|EX|EY)=(-?\d+)', lambda m: f'{m.group(1)}={r[m.group(1)]}', g)
    return re.sub(r'EDGE=(\d)', lambda m: 'EDGE=' + {'1': '3', '3': '1', '2': '4', '4': '2'}.get(m.group(1), m.group(1)), g, 1)
def reverse(k):
    c.execute('''update t_connector set Start_Object_ID=End_Object_ID, End_Object_ID=Start_Object_ID,
                 Start_Edge=End_Edge, End_Edge=Start_Edge, PtStartX=PtEndX, PtEndX=PtStartX, PtStartY=PtEndY, PtEndY=PtStartY
                 where Connector_ID=?''', (k['Connector_ID'],))
    for dl in c.execute('select Instance_ID, Geometry, Style, Path from t_diagramlinks where ConnectorID=?', (k['Connector_ID'],)).fetchall():
        st = dl['Style'] or ''
        so, eo = re.search(r'SOID=([^;]*);', st), re.search(r'EOID=([^;]*);', st)
        if so and eo:
            st = st.replace(f'SOID={so.group(1)};', 'SOID=@@;').replace(f'EOID={eo.group(1)};', f'EOID={so.group(1)};').replace('SOID=@@;', f'SOID={eo.group(1)};')
        p = ';'.join(reversed([x for x in (dl['Path'] or '').split(';') if x])) + ';' if dl['Path'] else dl['Path']
        c.execute('update t_diagramlinks set Geometry=?, Style=?, Path=? where Instance_ID=?', (swap_geom(dl['Geometry']), st, p, dl['Instance_ID']))
TEMPLATE = {s: c.execute(f"""select k.*, x.Description xd from t_connector k join t_xref x on x.Client=k.ea_guid and x.Name='Stereotypes'
              join t_object a on a.Object_ID=k.Start_Object_ID where k.Stereotype=? and x.Description like ?
              and a.Stereotype=? limit 1""", (s, f'%FQName=FRAME_Profile::{s};%', a)).fetchone()
            for s, a in (('served by', 'FRAME_User_Need'), ('component of', 'FRAME_Low_Level_Data_Flow'))}
def retype(k, stereo):
    t = TEMPLATE[stereo]
    c.execute('''update t_connector set Connector_Type=?, Stereotype=?, SubType=?, Direction=?, SourceIsAggregate=?, DestIsAggregate=?,
                 SourceIsNavigable=?, DestIsNavigable=?, Btm_Mid_Label=?, SourceStyle=?, DestStyle=?,
                 Name=case when lower(replace(coalesce(Name,''),' ','')) in ('','belongsto','servedby','componentof') then NULL else Name end
                 where Connector_ID=?''',
              (t['Connector_Type'], stereo, t['SubType'], t['Direction'], t['SourceIsAggregate'], t['DestIsAggregate'],
               t['SourceIsNavigable'], t['DestIsNavigable'], t['Btm_Mid_Label'], t['SourceStyle'], t['DestStyle'], k['Connector_ID']))
    xref_set(k['ea_guid'], t['xd'])
def has(s, e, stereo):
    return c.execute('select 1 from t_connector where Start_Object_ID=? and End_Object_ID=? and Stereotype=?', (s, e, stereo)).fetchone()
links = lambda: [k for k in c.execute('select * from t_connector').fetchall()
                 if k['Start_Object_ID'] in O and k['End_Object_ID'] in O
                 and O[k['Start_Object_ID']]['top'] == REPO and O[k['End_Object_ID']]['top'] == REPO]
S = lambda k: O[k['Start_Object_ID']]; E = lambda k: O[k['End_Object_ID']]
lab = lambda k: f'{S(k)["name"]} «{k["Stereotype"] or k["Connector_Type"]}» {E(k)["name"]}'
FLOW = {'FRAME_Low_Level_Data_Flow': 0, 'FRAME_High_Level_Data_Flow': 1}
sec = {i: [] for i in range(1, 8)}

for k in links():
    s, e, st = S(k), E(k), k['Stereotype'] or ''
    # 1
    if st == 'belongs to' and s['st'] == 'FRAME_Low_Level_Function' and e['st'] == 'FRAME_User_Need':
        if has(k['End_Object_ID'], k['Start_Object_ID'], 'served by'):
            delete(k); sec[1].append(f'- {lab(k)}: removed, «served by» exists')
        else:
            reverse(k); retype(k, 'served by'); sec[1].append(f'- {e["name"]} «served by» {s["name"]} (was {lab(k)})')
    # 2
    elif st == 'served by' and s['name'] == '5.3.1.2' and e['name'] == 'F1.1 Set up Contract':
        delete(k); sec[2].append(f'- {lab(k)}: removed')
    # 3
    elif st == 'served by' and s['st'] in FLOW and e['st'] in FLOW:
        retype(k, 'component of'); sec[3].append(f'- {s["name"]} «component of» {e["name"]} (was «served by»)')
    # 4
    elif st == 'component of' and s['st'] in FLOW and e['st'].endswith('Function'):
        delete(k); sec[4].append(f'- {lab(k)}: removed')
    # 5
    elif k['Connector_Type'] == 'Aggregation' and not st and s['st'] in FLOW and e['st'] in FLOW:
        a, b = s, e
        root = lambda f: re.match(r'(To|From) ', f['name'])
        sub = lambda f: re.match(r'^[a-z]+\.[a-z]', f['name'])
        if FLOW[a['st']] < FLOW[b['st']] or root(b) or (sub(a) and not sub(b)): rev = False
        elif FLOW[a['st']] > FLOW[b['st']] or root(a) or (sub(b) and not sub(a)): rev = True
        else:
            sec[5].append(f'- left, direction not clear: {lab(k)}'); continue
        ps, pe = (k['End_Object_ID'], k['Start_Object_ID']) if rev else (k['Start_Object_ID'], k['End_Object_ID'])
        if has(ps, pe, 'component of'):
            delete(k); sec[5].append(f'- {lab(k)}: removed, «component of» exists')
        else:
            if rev: reverse(k)
            retype(k, 'component of'); sec[5].append(f'- {O[ps]["name"]} «component of» {O[pe]["name"]} (was plain Aggregation{", reversed" if rev else ""})')
    elif k['Connector_Type'] == 'Assembly' and s['st'] in FLOW and e['st'] in FLOW:
        sec[5].append(f'- left, direction not clear: {lab(k)} (Assembly)')
    # 6
    elif k['Connector_Type'] == 'Association' and not st and s['st'] == 'FRAME_High_Level_Function' and e['st'] == 'FRAME_Low_Level_Function':
        if c.execute("select 1 from t_connector where Start_Object_ID=? and Stereotype='component of'", (k['End_Object_ID'],)).fetchone():
            delete(k); sec[6].append(f'- {lab(k)}: removed ({e["name"]} has a «component of» parent)')
        else:
            sec[6].append(f'- left: {lab(k)} ({e["name"]} has no parent)')
# 7
for d in c.execute("select Diagram_ID, Name from t_diagram where Name like '%Inter-urban Management Traffic Strategy%'").fetchall():
    n = d['Name'].replace('Inter-urban Management Traffic Strategy', 'Inter-urban Traffic Management Strategy')
    c.execute('update t_diagram set Name=? where Diagram_ID=?', (n, d['Diagram_ID'])); sec[7].append(f'- diagram "{d["Name"]}" → "{n}"')

title = {1: 'Low-Level Function «belongs to» User Need → User Need «served by» function', 2: 'User Need 5.3.1.2 «served by» F1.1',
         3: 'Data flow «served by» data flow', 4: 'Low-level data flow «component of» a function',
         5: 'Plain UML Aggregation between data flows', 6: 'Plain UML Association high-level → low-level function', 7: 'Diagram name'}
out = ['# FRAME Repository: last links against the conventions (2026-12-21)', '',
       'Script: `tools/fixes/2026-12-21_repository_link_types.py`. Found by the review summary of PR #95 (`reports/pr95_review_summary.md`, section 5).', '']
for i in sec:
    out += [f'## {i}. {title[i]} ({len(sec[i])})', ''] + sorted(sec[i]) + ['']
open(rep, 'w', encoding='utf-8').write('\n'.join(out))
print(', '.join(f'{i}: {len(sec[i])}' for i in sec))
if APPLY: c.commit()
