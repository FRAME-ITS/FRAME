"""Model clean-up found by the review of the User and Installation Guides (2026-12-04).

Main landing page (European Intelligent Transport Systems Framework Architecture):
  - new navigation cell "National Body" (image NationalBody.png, same style as the other tiles) → National Body Landing Page;
    the small link icons at the bottom move down to make room
  - logo: "FRAME NEXT" → "FRAME" (the FRAME-NEXT project has ended; same logo without "NEXT")
  - welcome text without "V5"; the "User Guide" icon links to the GitHub releases (guides are attached there) instead of frame-next.eu
New Architecture Subset Landing Page (User Architecture Template): the texts copied from the National Body / NAP landing pages
  ("Welcome to the Landing Page of National Body Reference Architecture", "TBD: Introductory text to NAP", "Comming Soon 2023-2024")
  are replaced by a short introduction to the template; its "User Guide" icon links to the GitHub releases.
Functional Trees of F3.1.1 and F3.1.2 carried the title of F3.1 ("Provide Traffic Control").
FRAME Meta Model: element "Fuctional Area" → "Functional Area"; the 6 meta-model relationships added on 2026-11-06/07 that were
  not shown on the FRAME_Metamodel diagram are added to it.
Terminator "Hazardous Goods Vehicle Route Monitoring" gets the mnemonic (alias) "ors.hgvm" used by its data flows.

usage: python tools/fixes/2026-12-04_landing_pages_and_cleanup.py model.qea report.md [--apply]
"""
import sys, os, re, sqlite3, uuid, random, datetime
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
guid = lambda: '{' + str(uuid.uuid4()).upper() + '}'
ins = lambda t, d: f'insert into {t} ({",".join(chr(34) + k + chr(34) for k in d)}) values ({",".join("?" * len(d))})'
duid = lambda: uuid.uuid4().hex[:8].upper()
ASSETS = os.path.join(os.path.dirname(__file__), 'assets')
log = []
dg = lambda n: c.execute('select Diagram_ID from t_diagram where Name=?', (n,)).fetchone()[0]
MAIN = dg('European Intelligent Transport Systems Framework Architecture')
TPL = dg('New Architecture Subset Landing Page')
NB = dg('National Body Landing Page')
def new_image(name, file):
    r = c.execute('select ImageID from t_image where Name=?', (name,)).fetchone()
    blob = open(os.path.join(ASSETS, file), 'rb').read()
    if r: c.execute('update t_image set Image=? where ImageID=?', (blob, r[0])); return r[0]
    iid = random.randint(10**8, 2**31 - 1)
    while c.execute('select 1 from t_image where ImageID=?', (iid,)).fetchone(): iid = random.randint(10**8, 2**31 - 1)
    c.execute('insert into t_image (ImageID, Name, Type, Image) values (?,?,?,?)', (iid, name, 'Bitmap', blob)); return iid

# 1. National Body tile on the main landing page
NAME = 'National Body Reference Architecture : National Body Landing Page'
if not c.execute('select 1 from t_object where Name=? and Object_Type="Text"', (NAME,)).fetchone():
    iid = new_image('NationalBody.png', 'NationalBody.png')
    src = dict(c.execute("select * from t_object where Name like 'Truckparking Reference Architecture%Landing Page' and Object_Type='Text'").fetchone())
    sdo = dict(c.execute('select * from t_diagramobjects where Diagram_ID=? and Object_ID=?', (MAIN, src['Object_ID'])).fetchone())
    o = dict(src); o.pop('Object_ID'); now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    o.update(Name=NAME, Note=NAME, PDATA1=str(NB), StyleEx=f'DefaultImage={iid};', ea_guid=guid(), CreatedDate=now, ModifiedDate=now)
    oid = c.execute(ins('t_object', o), list(o.values())).lastrowid
    # small link icons at the bottom move down by 60 to make room
    h = sdo['RectTop'] - sdo['RectBottom']
    for r in c.execute('select x.Object_ID, x.RectTop from t_diagramobjects x where x.Diagram_ID=? and x.RectTop<=?', (MAIN, sdo['RectBottom'] - 40)).fetchall():
        c.execute('update t_diagramobjects set RectTop=RectTop-60, RectBottom=RectBottom-60 where Diagram_ID=? and Object_ID=?', (MAIN, r['Object_ID']))
    x = dict(sdo); x.pop('Instance_ID'); x.update(Object_ID=oid, RectTop=sdo['RectBottom'] - 10, RectBottom=sdo['RectBottom'] - 10 - h,
                                                   ObjectStyle=f'DUID={duid()};', Sequence=sdo['Sequence'])
    c.execute(ins('t_diagramobjects', x), list(x.values()))
    log.append(f'- main landing page: navigation cell "National Body" added (→ National Body Landing Page); link icons below moved down')
# 2. logo FRAME NEXT → FRAME
lg = c.execute("select x.Object_ID, x.RectLeft, x.RectTop, x.RectRight, x.RectBottom, o.StyleEx from t_diagramobjects x join t_object o on o.Object_ID=x.Object_ID where x.Diagram_ID=? and o.Object_Type='Boundary'", (MAIN,)).fetchone()
img = re.search(r'ImageID=(\d+)', c.execute('select ObjectStyle from t_diagramobjects where Diagram_ID=? and Object_ID=?', (MAIN, lg['Object_ID'])).fetchone()[0]).group(1)
c.execute('update t_image set Image=?, Name=? where ImageID=?', (open(os.path.join(ASSETS, 'frame_logo_landing.png'), 'rb').read(), 'FRAME logo', int(img)))
hgt = lg['RectTop'] - lg['RectBottom']; w = round(hgt * 1044 / 680)
c.execute('update t_diagramobjects set RectRight=? where Diagram_ID=? and Object_ID=?', (lg['RectLeft'] + w, MAIN, lg['Object_ID']))
log.append('- main landing page: logo "FRAME NEXT" replaced by the same logo without "NEXT"')
c.execute("update t_object set Note=replace(Note,'Framework Architecture V5','Framework Architecture') where Object_ID in (select Object_ID from t_diagramobjects where Diagram_ID=?) and Note like '%Framework Architecture V5%'", (MAIN,))
REL = 'https://github.com/FRAME-ITS/FRAME/releases'
n = c.execute(f"update t_object set Name=? where Name='https://frame-next.eu/downloads-and-documents/' and Object_Type='Text'", (REL,)).rowcount
log.append(f'- welcome text without "V5"; {n} "User Guide" link(s) frame-next.eu → {REL}')
# 3. template landing page texts
#    The texts on the template page are objects shared with other landing pages (National Body, NAP, SSTP).
#    Shared objects are not changed: the template gets its own copy (package User Architecture Template),
#    and a shared placeholder is only taken off the template diagram.
TPKG = c.execute("select Package_ID from t_package where Name='User Architecture Template'").fetchone()[0]
def on_tpl(like):
    return c.execute("select o.* from t_diagramobjects x join t_object o on o.Object_ID=x.Object_ID where x.Diagram_ID=? and o.Note like ?", (TPL, like)).fetchone()
def shared(oid):
    return c.execute('select count(distinct Diagram_ID) from t_diagramobjects where Object_ID=?', (oid,)).fetchone()[0] > 1
def tpl_text(like, new):
    r = on_tpl(like)
    if not r: return 0
    if shared(r['Object_ID']):
        o = dict(r); o.pop('Object_ID'); o.update(ea_guid=guid(), Package_ID=TPKG, Note=new)
        oid = c.execute(ins('t_object', o), list(o.values())).lastrowid
        c.execute('update t_diagramobjects set Object_ID=? where Diagram_ID=? and Object_ID=?', (oid, TPL, r['Object_ID']))
    else:
        c.execute('update t_object set Note=? where Object_ID=?', (new, r['Object_ID']))
    return 1
tpl_text('National Body Reference Architecture by NAPCORE%', 'New Architecture Subset')
tpl_text('Welcome to the Landing Page of National Body%', 'Landing page of your new architecture subset (User Architecture Template).\r\n\r\nThe boxes below open the diagrams of the views: 00 Motivational Layer, 01 User Needs, 02 Functional View, 03 Organisational View, 04 Physical View, 05 Communication View and 06 Security View. The diagrams are empty and are filled while you build your architecture subset.\r\n\r\nHow to start: see the FRAME User Guide, section 4.7 and chapter 5 (attached to each release on GitHub).')
for like in ('%TBD: Introductory text to NAP%', 'Comming Soon%'):
    r = on_tpl(like)
    if r:
        c.execute('delete from t_diagramobjects where Diagram_ID=? and Object_ID=?', (TPL, r['Object_ID']))
        if not c.execute('select 1 from t_diagramobjects where Object_ID=?', (r['Object_ID'],)).fetchone():
            c.execute('delete from t_xref where Client=?', (r['ea_guid'],)); c.execute('delete from t_object where Object_ID=?', (r['Object_ID'],))
log.append('- New Architecture Subset Landing Page: National Body / NAP placeholder texts replaced by an introduction to the template (own text objects; the shared objects on the NB, NAP and SSTP landing pages are unchanged)')
# 4. functional tree titles
for old, new in (('Functional Tree of F3.1.1 Provide Traffic Control', 'Functional Tree of F3.1.1 Provide Urban Traffic Management'),
                 ('Functional Tree of F3.1.2 Provide Traffic Control', 'Functional Tree of F3.1.2 Provide Inter-urban Traffic Management')):
    if c.execute('update t_diagram set Name=? where Name=?', (new, old)).rowcount: log.append(f'- diagram "{old}" → "{new}"')
# 5. meta model
if c.execute("update t_object set Name='Functional Area' where Name='Fuctional Area'").rowcount: log.append('- FRAME Meta Model: "Fuctional Area" → "Functional Area"')
META = [r[0] for r in c.execute("select Package_ID from t_package where Name in ('FRAME_Metamodel','FRAME Meta Model')")]
MD = dg('FRAME_Metamodel'); M = ','.join(map(str, META))
dobj = {r['Object_ID']: r for r in c.execute('select Object_ID, ObjectStyle from t_diagramobjects where Diagram_ID=?', (MD,))}
tmpl = dict(c.execute('select * from t_diagramlinks where DiagramID=? limit 1', (MD,)).fetchone()); tmpl.pop('Instance_ID')
for k in c.execute(f"""select k.Connector_ID, k.Start_Object_ID s, k.End_Object_ID t, k.Stereotype st, (select Name from t_object where Object_ID=k.Start_Object_ID) sn,
                       (select Name from t_object where Object_ID=k.End_Object_ID) tn from t_connector k join t_object o on o.Object_ID=k.Start_Object_ID
                       where o.Package_ID in ({M}) and k.Connector_ID not in (select ConnectorID from t_diagramlinks where DiagramID=?)""", (MD,)).fetchall():
    if k['s'] not in dobj or k['t'] not in dobj: log.append(f'- NOT on diagram (end missing): «{k["st"]}» {k["sn"]} → {k["tn"]}'); continue
    so = re.search(r'DUID=([^;]+);', dobj[k['s']]['ObjectStyle'] or ''); eo = re.search(r'DUID=([^;]+);', dobj[k['t']]['ObjectStyle'] or '')
    dl = dict(tmpl); dl.update(ConnectorID=k['Connector_ID'], Geometry='SX=0;SY=0;EX=0;EY=0;', Path=None, Hidden=0,
                               Style=f'Mode=3;EOID={eo.group(1) if eo else ""};SOID={so.group(1) if so else ""};Color=-1;LWidth=0;')
    c.execute(ins('t_diagramlinks', dl), list(dl.values()))
    log.append(f'- FRAME_Metamodel diagram: «{k["st"]}» {k["sn"]} → {k["tn"]} shown')
# 6. mnemonic
if c.execute("update t_object set Alias='ors.hgvm' where Name='Hazardous Goods Vehicle Route Monitoring' and Stereotype='FRAME_Terminator' and (Alias is null or Alias='')").rowcount:
    log.append('- Terminator Hazardous Goods Vehicle Route Monitoring: alias (mnemonic) "ors.hgvm"')
open(rep, 'w', encoding='utf-8').write('# Landing pages and clean-up after the guide review (2026-12-04)\n\nScript: `tools/fixes/2026-12-04_landing_pages_and_cleanup.py`.\n\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
if APPLY: c.commit()
