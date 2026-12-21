"""Every User Need, topic, service and group only once in the model; last two data-flow links (decided 2026-12-21).

usage: python tools/fixes/2026-12-21_user_needs_once.py model.qea report.md [--apply]

1. Copies of FRAME Repository user-need elements in the reference architectures are merged into the FRAME Repository
   element (same name and level): its links move to the FRAME Repository element, a link that would then exist twice
   is removed, the diagrams of the reference architecture show the FRAME Repository element instead of the copy.
   This covers the NAP RA copy of topic 6.5.1 and User Needs 6.5.1.1-8, and the C-ITS group 11 and its services
   1-3, which the C-ITS RA held as copies (group and services 1-2 with the stereotype User Need).
   Of the two groups "11 C-ITS" in the FRAME Repository the one without links is merged into the other.
2. "FRAME_User_Needs topic 6 Future Message" (C-ITS RA) is a topic: stereotype User Need -> User Need Topic.
3. Links between user-need elements of different levels become «belongs to» part -> whole (User Need -> Topic ->
   Service -> Group); plain UML links are retyped, links drawn whole -> part are reversed, duplicates removed.
4. Data flows (decided by the git maintainer 2026-12-21, checked in the diagrams): ft-monitor_PT_Fleet_inputs
   «component of» ft-mpto_inputs (was an Assembly ft-mpto_inputs -> ft-monitor_PT_Fleet_inputs);
   to-bridge_and_tunnel_outputs «component of» to-mt_outputs (was a plain Aggregation).
"""
import sys, sqlite3, re, uuid
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
pk = {r[0]: (r[1], r[2]) for r in c.execute('select Package_ID, Name, Parent_ID from t_package')}
def top(p):
    s = []
    while p in pk and pk[p][1] != 0: s.append(pk[p][0]); p = pk[p][1]
    return (list(reversed(s)) + [''])[0]
def obj(i): return c.execute('select * from t_object where Object_ID=?', (i,)).fetchone()
REPO = 'Frame Repository'
UN = {'FRAME_User_Need': 0, 'FRAME_User_Need_Topic': 1, 'FRAME_User_Need_Service': 2, 'FRAME_User_Need_Group': 3}
log = {i: [] for i in range(1, 5)}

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
def template(stereo, src_st):
    return c.execute(f"""select k.*, x.Description xd from t_connector k join t_xref x on x.Client=k.ea_guid and x.Name='Stereotypes'
              join t_object a on a.Object_ID=k.Start_Object_ID where k.Stereotype=? and x.Description like ? and a.Stereotype=? limit 1""",
                     (stereo, f'%FQName=FRAME_Profile::{stereo};%', src_st)).fetchone()
T_BEL = template('belongs to', 'FRAME_User_Need'); T_COMP = template('component of', 'FRAME_High_Level_Data_Flow')
def retype(k, t):
    c.execute('''update t_connector set Connector_Type=?, Stereotype=?, SubType=?, Direction=?, SourceIsAggregate=?, DestIsAggregate=?,
                 SourceIsNavigable=?, DestIsNavigable=?, Btm_Mid_Label=?, SourceStyle=?, DestStyle=?, Name=NULL where Connector_ID=?''',
              (t['Connector_Type'], t['Stereotype'], t['SubType'], t['Direction'], t['SourceIsAggregate'], t['DestIsAggregate'],
               t['SourceIsNavigable'], t['DestIsNavigable'], t['Btm_Mid_Label'], t['SourceStyle'], t['DestStyle'], k['Connector_ID']))
    xref_set(k['ea_guid'], t['xd'])
def where(i): return top(obj(i)['Package_ID'])

def merge(keep, drop, why):
    K, D = obj(keep), obj(drop)
    for k in c.execute('select * from t_connector where ? in (Start_Object_ID, End_Object_ID)', (drop,)).fetchall():
        s = keep if k['Start_Object_ID'] == drop else k['Start_Object_ID']; t = keep if k['End_Object_ID'] == drop else k['End_Object_ID']
        if s == t or c.execute("select 1 from t_connector where Start_Object_ID=? and End_Object_ID=? and ifnull(Stereotype,'')=ifnull(?,'') and Connector_ID<>?",
                               (s, t, k['Stereotype'], k['Connector_ID'])).fetchone():
            delete(k)
        else:
            c.execute('update t_connector set Start_Object_ID=?, End_Object_ID=? where Connector_ID=?', (s, t, k['Connector_ID']))
    # diagrams of the copy show the kept element
    for d in c.execute('select Instance_ID, Diagram_ID from t_diagramobjects where Object_ID=?', (drop,)).fetchall():
        if c.execute('select 1 from t_diagramobjects where Diagram_ID=? and Object_ID=?', (d['Diagram_ID'], keep)).fetchone():
            c.execute('delete from t_diagramobjects where Instance_ID=?', (d['Instance_ID'],))
        else:
            c.execute('update t_diagramobjects set Object_ID=? where Instance_ID=?', (keep, d['Instance_ID']))
    dn, kn = re.sub(r'<[^>]+>', ' ', D['Note'] or '').strip(), re.sub(r'<[^>]+>', ' ', K['Note'] or '').strip()
    note = ''
    if dn and dn[:60] not in kn:
        c.execute('update t_object set Note=? where Object_ID=?', ((K['Note'] or '') + '\r\n\r\n' + D['Note'], keep)); note = ', note added'
    for tb in ('t_objectproperties', 't_attribute', 't_operation', 't_objectrequires'):
        c.execute(f'delete from {tb} where Object_ID=?', (drop,))
    c.execute('delete from t_xref where Client=?', (D['ea_guid'],)); c.execute('delete from t_object where Object_ID=?', (drop,))
    log[1].append(f'- {where(keep) if False else ""}“{D["Name"]}” ({(D["Stereotype"] or "")[6:]}, {why}) merged into the FRAME Repository {(K["Stereotype"] or "")[6:]}{note}')

# 1. copies of FRAME Repository user-need elements
rows = c.execute("select Object_ID, trim(Name) n, Stereotype st, Package_ID from t_object where Stereotype in (%s)" % ','.join('?' * len(UN)), list(UN)).fetchall()
repo = {}
for r in rows:
    if top(r['Package_ID']) == REPO: repo.setdefault(r['n'], []).append(r)
# the two FRAME Repository groups "11 C-ITS": keep the one with links
deg = lambda i: c.execute('select count(*) from t_connector where ? in (Start_Object_ID, End_Object_ID)', (i,)).fetchone()[0]
for n, lst in repo.items():
    if len(lst) > 1:
        lst.sort(key=lambda r: -deg(r['Object_ID']))
        for r in lst[1:]:
            merge(lst[0]['Object_ID'], r['Object_ID'], 'second copy in the FRAME Repository')
        repo[n] = lst[:1]
for r in rows:
    if top(r['Package_ID']) != REPO and r['n'] in repo and obj(r['Object_ID']):
        merge(repo[r['n']][0]['Object_ID'], r['Object_ID'], top(r['Package_ID']))
# 2. topic 6 of the C-ITS RA
t6 = c.execute("select * from t_object where trim(Name)='FRAME_User_Needs topic 6 Future Message' and Stereotype='FRAME_User_Need'").fetchone()
if t6:
    tx = c.execute("select x.Description from t_xref x join t_object o on o.ea_guid=x.Client where o.Stereotype='FRAME_User_Need_Topic' and x.Name='Stereotypes' limit 1").fetchone()[0]
    c.execute("update t_object set Stereotype='FRAME_User_Need_Topic' where Object_ID=?", (t6['Object_ID'],))
    c.execute("update t_xref set Description=? where Client=? and Name='Stereotypes'", (tx, t6['ea_guid']))
    log[2].append(f'- “{t6["Name"]}”: stereotype User Need → User Need Topic')
# 3. links between user-need elements
O = {r['Object_ID']: r for r in c.execute("select Object_ID, trim(Name) n, Stereotype st, Package_ID from t_object")}
for k in c.execute('select * from t_connector').fetchall():
    s, e = O.get(k['Start_Object_ID']), O.get(k['End_Object_ID'])
    if not s or not e or s['st'] not in UN or e['st'] not in UN or top(s['Package_ID']) in ('FRAME Meta Model', 'FRAME Toolsetup'): continue
    ls, le = UN[s['st']], UN[e['st']]
    lab = f'{s["n"]} «{k["Stereotype"] or k["Connector_Type"]}» {e["n"]}'
    if ls == le:
        log[3].append(f'- left (same level): {lab}'); continue
    part, whole = (s, e) if ls < le else (e, s)
    if k['Stereotype'] == 'belongs to' and ls < le: continue
    if c.execute("select 1 from t_connector where Start_Object_ID=? and End_Object_ID=? and Stereotype='belongs to' and Connector_ID<>?",
                 (part['Object_ID'], whole['Object_ID'], k['Connector_ID'])).fetchone():
        delete(k); log[3].append(f'- {lab}: removed, «belongs to» exists'); continue
    if ls > le: reverse(k)
    retype(k, T_BEL)
    log[3].append(f'- {part["n"]} «belongs to» {whole["n"]} (was {lab})')
# 4. data flows
def flow(n): return c.execute("select Object_ID from t_object where trim(Name)=? and Stereotype='FRAME_High_Level_Data_Flow'", (n,)).fetchone()[0]
for whole, part, typ in (('ft-mpto_inputs', 'ft-monitor_PT_Fleet_inputs', 'Assembly'), ('to-mt_outputs', 'to-bridge_and_tunnel_outputs', 'Aggregation')):
    W, P = flow(whole), flow(part)
    k = c.execute("select * from t_connector where Connector_Type=? and ifnull(Stereotype,'')='' and ((Start_Object_ID=? and End_Object_ID=?) or (Start_Object_ID=? and End_Object_ID=?))",
                  (typ, W, P, P, W)).fetchone()
    if not k: sys.exit(f'{whole} – {part}: link not found')
    rev = k['Start_Object_ID'] == W
    if rev: reverse(k)
    retype(k, T_COMP)
    log[4].append(f'- {part} «component of» {whole} (was plain {typ} {whole} → {part})' if rev else f'- {part} «component of» {whole} (was plain {typ})')

title = {1: 'User-need elements merged', 2: 'Stereotype corrected', 3: 'Links between user-need elements', 4: 'Data flows (decided 2026-12-21)'}
out = ['# User needs only once in the model; last data-flow links (2026-12-21)', '',
       'Script: `tools/fixes/2026-12-21_user_needs_once.py`.', '']
for i in log:
    out += [f'## {i}. {title[i]} ({len(log[i])})', ''] + log[i] + ['']
open(rep, 'w', encoding='utf-8').write('\n'.join(out))
print(', '.join(f'{i}: {len(log[i])}' for i in log))
if APPLY: c.commit()
