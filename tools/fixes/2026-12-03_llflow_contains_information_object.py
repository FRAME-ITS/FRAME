"""Low-level data flow «contains» Information Object (decided by the git maintainer 2026-12-03).

The FRAME Meta Model had LL Data Flow «contains» Data_Object, while the reference architectures (NAP RA 12 links, eCall 1) and
the Quick Linker draw LL Data Flow «contains» Information Object. Decided: a low-level data flow contains Information Objects;
an Information Object contains Data Objects (Physical Data Flow «contains» Information Object unchanged).
  - FRAME Meta Model: LL Data Flow «contains» Data_Object → LL Data Flow «contains» InformationObject (same connector, diagram
    link moved to the InformationObject box)
  - NAP RA: "ID verification result" (_later use, FRAME_Data_Object, the only target of 2 LL-flow «contains» links) becomes an
    Information Object next to the other NAP Information Objects (_later use/Information Object)
The Quick Linker rule LL Data Flow «contains» Data Object is dropped in 2026-11-06_mdg_technology_V1.3.py;
2026-11-06_toolsetup_V1.3.py then removes it from FRAME_Profile.

usage: python tools/fixes/2026-12-03_llflow_contains_information_object.py model.qea report.md [--apply]
"""
import sys, re, sqlite3, uuid
path, rep = sys.argv[1:3]; APPLY = '--apply' in sys.argv
c = sqlite3.connect(path); c.row_factory = sqlite3.Row
guid = lambda: '{' + str(uuid.uuid4()).upper() + '}'
log = []
META = [r[0] for r in c.execute("select Package_ID from t_package where Name in ('FRAME_Metamodel','FRAME Meta Model')")]
M = ','.join(map(str, META))
io = c.execute(f"select Object_ID from t_object where Package_ID in ({M}) and Stereotype='FRAME_Information_Object' and Name='InformationObject'").fetchone()[0]
for k in c.execute(f"""select k.Connector_ID from t_connector k join t_object s on s.Object_ID=k.Start_Object_ID join t_object t on t.Object_ID=k.End_Object_ID
                      where k.Stereotype='contains' and s.Stereotype='FRAME_Low_Level_Data_Flow' and t.Stereotype='FRAME_Data_Object'
                      and s.Package_ID in ({M})""").fetchall():
    k = k[0]
    c.execute('update t_connector set End_Object_ID=? where Connector_ID=?', (io, k))
    for dl in c.execute('select Instance_ID, DiagramID, Style from t_diagramlinks where ConnectorID=?', (k,)).fetchall():
        o = c.execute('select ObjectStyle from t_diagramobjects where Diagram_ID=? and Object_ID=?', (dl['DiagramID'], io)).fetchone()
        duid = re.search(r'DUID=([^;]*);', o[0] or '').group(1) if o else None
        st = re.sub(r'EOID=[^;]*;', f'EOID={duid};' if duid else '', dl['Style'] or '')
        c.execute("update t_diagramlinks set Style=?, Geometry='SX=0;SY=0;EX=0;EY=0;' where Instance_ID=?", (st, dl['Instance_ID']))
    log.append('- FRAME Meta Model: FRAME_Low_Level_Data_Flow «contains» Data_Object → «contains» InformationObject')
# reference architectures: Data Objects that are the target of LL Data Flow «contains» become Information Objects
for o in c.execute(f"""select distinct t.Object_ID, t.Name, t.Package_ID, t.ea_guid from t_connector k join t_object s on s.Object_ID=k.Start_Object_ID
                       join t_object t on t.Object_ID=k.End_Object_ID where k.Stereotype='contains' and s.Stereotype='FRAME_Low_Level_Data_Flow'
                       and t.Stereotype='FRAME_Data_Object' and t.Package_ID not in ({M})""").fetchall():
    other = c.execute("""select count(*) from t_connector k join t_object s on s.Object_ID=k.Start_Object_ID
                         where k.End_Object_ID=? and not (k.Stereotype='contains' and s.Stereotype='FRAME_Low_Level_Data_Flow')""", (o['Object_ID'],)).fetchone()[0]
    if other: sys.exit(f'{o["Name"]}: has other incoming links – decide by hand')
    sib = c.execute("""select Package_ID from t_object where Stereotype='FRAME_Information_Object' and Package_ID in
                       (select Package_ID from t_package where Parent_ID=? or Package_ID=?) group by Package_ID order by count(*) desc""",
                    (o['Package_ID'], o['Package_ID'])).fetchone()
    pkg = sib[0] if sib else o['Package_ID']
    c.execute("update t_object set Stereotype='FRAME_Information_Object', Object_Type='Object', Package_ID=? where Object_ID=?", (pkg, o['Object_ID']))
    c.execute("delete from t_xref where Client=? and Name='Stereotypes'", (o['ea_guid'],))
    c.execute("""insert into t_xref (XrefID, Name, Type, Visibility, Partition, Description, Client, Supplier)
                 values (?, 'Stereotypes', 'element property', 'Public', '0', ?, ?, '<none>')""",
              (guid(), '@STEREO;Name=FRAME_Information_Object;FQName=FRAME_Profile::FRAME_Information_Object;@ENDSTEREO;', o['ea_guid']))
    pn = c.execute('select Name from t_package where Package_ID=?', (pkg,)).fetchone()[0]
    log.append(f'- "{o["Name"]}": FRAME_Data_Object → FRAME_Information_Object, moved to package "{pn}"')
left = c.execute("""select count(*) from t_connector k join t_object s on s.Object_ID=k.Start_Object_ID join t_object t on t.Object_ID=k.End_Object_ID
                    where k.Stereotype='contains' and s.Stereotype='FRAME_Low_Level_Data_Flow' and t.Stereotype<>'FRAME_Information_Object'""").fetchone()[0]
log.append(f'\nLL Data Flow «contains» links whose target is not an Information Object: {left}')
open(rep, 'w', encoding='utf-8').write('# Low-level data flow «contains» Information Object (2026-12-03)\n\n'
    'Script: `tools/fixes/2026-12-03_llflow_contains_information_object.py`.\n\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
if APPLY: c.commit()
