# PR #95 – review summary

For the FRAME Maintainers. This summary lets you review pull request [#95](https://github.com/FRAME-ITS/FRAME/pull/95) without Enterprise Architect and without reading 6,000 changes. It compares the model exports (`export/`, one YAML file per package) of the base `release/5.3.0` (working model 5.3-dev) with the PR head `fix/model-conventions` (b257ac1). Every number below comes from that comparison; the full list of changed links is in [`pr95_review_changes.csv`](pr95_review_changes.csv).

**What you are asked to confirm** (about 30–45 minutes):

1. **The rules** (section 2) are right. All changes were made by scripts that apply these rules. `tools/check.py` of this PR, run again on 21.12.2026: release 5.2 has 322 errors, the PR head 0 errors and 12 warnings. Section 5 describes the last fixes and the rules added on 21.12.2026.
2. **Nothing was lost** (section 3): every removed or renamed element and every removed link is listed with its reason.
3. **The content decisions marked ⚠** (section 3.4): issues #82, #84, #85 and #87, decided on 7.11.2026, change meaning, not only form.
4. **The sample** (section 4): 20 changes picked at random look right. 8 of them have a link to the page on FRAME Online, which already shows the model of this PR.

The IN/OUT relabelling of data flows (category C) is decided by **TCP-2026-01** (vote 24.12.2026–7.1.2027) and is not part of this review.

## 1. What changed, in numbers

Links (connectors): **14,445 before → 14,303 after**. Of the links before, 8,339 are unchanged, 5,905 changed and 201 were removed; 59 were added. Elements: **5,425 → 5,394** (39 removed, 8 added; plus 31 orphaned elements without a package, which the export never contained).

| Category | Total | FRAME Repository | C-ITS RA | eCall RA | NAP RA | National Body RA | SSTP RA | Meta-model | Toolbox profile | Test Package |
|---|---|---|---|---|---|---|---|---|---|---|
| **A** Relationship name spelled the same way (meaning unchanged) | 4,898 | 4867 |  |  | 29 |  |  | 2 |  |  |
| **B** Direction corrected to part → whole (and similar) | 332 | 133 | 93 | 20 | 39 | 17 | 13 | 8 | 9 |  |
| **C** IN/OUT of data flows – **decided by TCP-2026-01**, not part of this review | 178 | 152 |  |  | 24 |  |  | 2 |  |  |
| **D** Plain UML link or wrong type → FRAME relationship of MDG V1.3 | 465 | 85 | 48 | 74 | 95 | 96 | 59 | 8 |  |  |
| **E** Link moved to the element it was merged into | 32 | 13 | 13 |  | 4 |  |  | 2 |  |  |
| **F** Links removed | 201 | 44 | 44 | 24 | 29 | 5 | 8 | 11 | 9 | 27 |
| **G** Links added | 59 | 10 | 1 |  | 6 | 5 |  | 5 | 32 |  |

RA = reference architecture. The Meta-model and the Toolbox profile define the stereotypes; they are not part of the architecture content.

## 2. The rules

### 2.1 FRAME Repository (functional view and user needs)

These conventions are taken from how the FRAME Repository 5.2 is modelled – the prevailing pattern became the rule. Category A and B changes and the FRAME Repository part of D follow from them.

| Relationship | Type in EA | From → to | Example |
|---|---|---|---|
| «component of» | Aggregation | part → whole: low-level function → high-level function → functional area → system; low-level data flow → high-level data flow (also high-level → high-level) | F3.1.1.14 «component of» F3.1.1 |
| «belongs to» | Association | part → whole: User Need → User Need Topic → Service → Group | 7.1.2.1 «belongs to» its topic 7.1.2 |
| «served by» | Association | User Need → low-level function that serves it | 7.4.1.46 «served by» F3.1.1.5.21 |
| «is Type of» | Abstraction | sub-terminator → terminator (#68) | a sub-terminator of External Service Provider «is Type of» External Service Provider |
| «contains» | Association | low-level data flow → Information Object (decided 3.12.2026); Application → low-level function / data store / physical data flow | |
| «IN» / «OUT» | Association | IN: function, functional area, system, terminator or data store → data flow; OUT: data flow → the same (**TCP-2026-01**) | |

A relationship name is written one way only (#86): «component of», not «Componentof» or «componentof»; «served by», not «Servedby»; «belongs to», not «belongsto». This is all of category A (4,988 links): the name is spelled differently, the link itself does not change.

### 2.2 Other relationship changes: reference architectures, meta-model and some FRAME Repository links

In the reference architectures many links between FRAME elements were plain UML links (Usage, Dependency, Realisation, Abstraction, Association without a stereotype) or had a relationship that the FRAME meta-model does not define for that pair of elements. MDG technology V1.3 defines one FRAME relationship for each pair of element types; the links were changed to it. The most frequent mappings (all of them in the CSV):

| Count | Link before | becomes | Note |
|---|---|---|---|
| 69 | Aggregation «component of» | Terminator «is Type of» Terminator |  |
| 49 | Association «defines» | ITS Service Added Value «delivers value to» Stakeholder |  |
| 44 | Abstraction (plain) | User Need «belongs to» User Need Topic | ends swapped |
| 38 | Association «belongsto» | User Need «belongs to» User Need Topic | ends swapped |
| 35 | Usage (plain) | Application «contains» Low Level Function |  |
| 32 | Aggregation «component of» | Low Level Function «component of» High Level Function | ends swapped |
| 32 | Dependency (plain) | ITS Service Process «triggers» ITS Service Process |  |
| 24 | Association «defines» | Actor «performs» Role | ends swapped |
| 24 | Association «adheres to» | Agreement «accepted by» Role |  |
| 23 | Dependency (plain) | ITS Business Process «triggers» ITS Business Process |  |
| 22 | Usage «Instantiate» | ITS Service Process «triggers» ITS Service Process |  |
| 20 | Usage (plain) | Application «contains» Physical Data Flow |  |
| 18 | Aggregation «Componentof» | Low Level Data Flow «component of» High Level Data Flow | ends swapped |
| 18 | Association «adheres to» | Role «adheres to» Agreement | ends swapped |
| 16 | Association (plain) | ITS Service «defines» User Need |  |
| 14 | Association «accepted by» | Role «adheres to» Agreement |  |
| 14 | Usage «Call» | ITS Service Process «triggers» ITS Service Process |  |
| 13 | Realisation (plain) | Stakeholder «defines» Requirement |  |
| 11 | Usage (plain) | Low Level Data Flow «contains» Information Object |  |
| 11 | Usage (plain) | Terminator «use» Physical Data Flow |  |
| 10 | Association «IN» | Component «use» Physical Data Flow |  |
| 10 | Association «OUT» | Component «use» Physical Data Flow | ends swapped |
| 10 | Abstraction (plain) | User Need «belongs to» User Need Topic |  |
| 10 | Aggregation «componentof» | User Need «served by» Low Level Function |  |

**Removed links:** a plain UML link between two elements for which the meta-model has no relationship (for example Role → Role, Component → Component, Information Object → Information Object) was removed; so was a plain link when a FRAME relationship between the same two elements already existed.

## 3. Nothing lost

### 3.1 Elements removed (39 in the export, 31 orphaned)

| Element | Type | Where | Why |
|---|---|---|---|
| (empty) | Text | Truckparking Reference Architecture (SSTP) | text box “Comming Soon 2023-2024” removed from the SSTP landing page (commit 630ee0f) |
| 6.5.1 National Access Point | User Need Topic | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.1 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.2 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.3 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.4 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.5 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.6 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.7 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 6.5.1.8 | User Need | NAP Reference Architecture/01 NAP User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| NAP Content Consumer | Actor | NAP Reference Architecture/03 NAP Organisational View/Actors | merged into the Actor “Content Consumer” (links moved, note kept) |
| NAP Content Provider | Actor | NAP Reference Architecture/03 NAP Organisational View/Actors | merged into the Actor “Content Provider” (links moved, note kept) |
| NAP | Stakeholder | NAP Reference Architecture/00 NAP Motivation Layer/Stakeholders | Stakeholder merged into “NAP Operator”; its 3 links were removed because NAP Operator already has the same ones |
| 11 C-ITS | User Need | C-ITS Reference Architecture/01 C-ITS User Needs/User Need Group | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| FRAME_User_Need Service 1 Road Safety | User Need | C-ITS Reference Architecture/01 C-ITS User Needs/User Need Service | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| FRAME_User_Need_Service 2 Traffic Efficiency | User Need | C-ITS Reference Architecture/01 C-ITS User Needs/User Need Service | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| FRAME_User_Need_Service 3 Driving Comfort | User Need Service | C-ITS Reference Architecture/01 C-ITS User Needs/User Need Service | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| DataObject | Data Object | FRAME Meta Model/FRAME_Metamodel | duplicate of Data_Object in the meta-model, merged into it |
| 11 C-ITS | User Need Group | Frame Repository/FRAME User Needs | copy of the FRAME Repository element merged into it (user needs only once, 21.12.2026); links moved, diagrams show the FRAME Repository element |
| 20 elements `FRAME_…1`, `…2` | test instances of 19 FRAME stereotypes | Test Package | Test Package removed (self-contained test of the meta-model; kept in the git history) |
| 31 elements without a package | functional areas, data stores, flows … named “Activity”, “Object”, “Interface” | none (EA integrity check: *Orphaned object*) | not in any diagram, no links (only EA_IMPORT_STUB had a link to itself); listed in `reports/fix_2026-11-06_orphaned_elements.md` |

### 3.2 Links removed (201)

- 49 with one of the removed elements above (27 of them in the Test Package);
- 54 duplicates: the same two elements stay linked by a FRAME relationship;
- 98 links removed by a rule (sections 2.2 and 5) or by a decision (13 links Business Expectation → Mission Statement, #85) – 82 in reference architectures, meta-model and profile – and 16 in the FRAME Repository:

  - «belongsto» F8.4.1 Provide Freight Transport User Interface → F8.4.1 Provide Freight Transport User Interface
  - «componentof» td.hgvd-route_request_response → F9.4 Provide Hazardous Goods Management
  - plain UML Association F5.15.1 Provide Detection for the Vehicle Surroundings → F5.15.3.1 Predict Host Vehicle Trajectory
  - «Servedby» 5.3.1.2 → F1.1 Set up Contract
  - «componentof» fo.co-request_PSAP_data_output → fo.co-PSAP_data_inputs
  - «componentof» mt.mffo_historic_intre-urban_traffic_data → mt.mffo_historic_road_network_data
  - «componentof» mt.mffo_historic_urban_traffic_data → mt.mffo_historic_road_network_data
  - «componentof» mt.mffo_current_inter-urban_traffic_data → mt.mffo_current_road_network_data
  - plain UML Association F5.15.1 Provide Detection for the Vehicle Surroundings → F5.15.5 Collect & forward local Host Vehicle conditions
  - plain UML Association F5.15 Provide In-vehicle Detection and Analysis → F5.15.3.2 Analyse Road Situation around Host Vehicle
  - «component of» fo.co-PSAP_data_update → fo.co-PSAP_data_inputs
  - plain UML Association F5.15 Provide In-vehicle Detection and Analysis → F5.15.3.1 Predict Host Vehicle Trajectory
  - «componentof» mt.mffo_current_urban_traffic_data → mt.mffo_current_road_network_data
  - «Componentof» flds-psef_location_data → flds-emergency_call_location
  - «componentof» fd.hgvd-implement_route → F9.4 Provide Hazardous Goods Management
  - «Componentof» flds-psef_location_data → flds-emergency_vehicle_location

  «component of» between two low-level data flows: the low-level flow is now «component of» the high-level parent instead (#80); the self-link of F8.4.1 (#62); the last fixes of section 5 (5.3.1.2 → F1.1, two flows «component of» F9.4, plain links from F5.15 / F5.15.1 to low-level functions that have their own parent).

### 3.3 Elements renamed (27)

| Before | After |
|---|---|
| https://frame-next.eu/downloads-and-documents/ | https://github.com/FRAME-ITS/FRAME/releases |
| Truckparking Reference Architecture : 00_Truckparking Landing Page | Truckparking Reference Architecture (SSTP) : 00_SSTP Landing Page |
| User Architecture Template :National Body Landing Page | User Architecture Template : New Architecture Subset Landing Page |
| Automatic provision of metadata vie machine to machine interface | Automatic provision of metadata via machine to machine interface |
| FRAME_Specification1 | Content Consumer data retrieval specifications |
| European Commision (EC) | European Commission (EC) |
| PSAP - eCall Mamagement Application | PSAP - eCall Management Application |
| Fuctional Area | Functional Area |
| Impacts | impacts |
| deliverd by | delivered by |
| instants of | instance of |
| 1.1.4 | 1.2.4 |
| 1.3 Adapability | 1.3 Adaptability |
| 1.4 Constrains | 1.4 Constraints |
| 1.9 Quality of Data | 1.9 Quality of Data Content |
| fft.fton-updated_Freight_Vehicle_capabilities | fft.ftom-updated_Freight_Vehicle_capabilities |
| fes-psef_iputs | fes-psef_inputs |
| tmmms-mffo_outputs | tmms-mffo_outputs |
| 3.4.1 Monitor Weather Conditions | F3.4.1 Monitor Weather Conditions |
| 3.4.2 Monitor Atmospheric Pollution | F3.4.2 Monitor Atmospheric Pollution |
| 3.4.3 Monitor Noise Pollution | F3.4.3 Monitor Noise Pollution |
| 3.4.4 Predict Environmental Conditions | F3.4.4 Predict Environmental Conditions |
| 3.4.7 Provide Environmental Management Operator Interface | F3.4.7 Provide Environmental Management Operator Interface |
| 3.4.8 Manage Environmental Conditions Data Store | F3.4.8 Manage Environmental Conditions Data Store |
| 3.4.10 Output Environmental Information | F3.4.10 Output Environmental Information |
| 3.4.11 Analyse Environmental Data and Implement Actions | F3.4.11 Analyse Environmental Data and Implement Actions |
| F3.1.2.14 Implement Inter-urban Management Traffic Strategy | F3.1.2.14 Implement Inter-urban Traffic Management Strategy |

Typos, missing “F” in the numbers of F3.4.x, User Need 1.1.4 → 1.2.4 (as in FRAME-NEXT D4.5) and landing-page names. Also: package “Functional Area F1 – Provide Electronic Payment **Facilties**” → “Facilities” (29 elements moved with it); stereotype corrected: FRAME_Reqirement → FRAME_Requirement, FRAME_Vision → FRAME_ITS_Vision; element type changed: “ID verification result” Data Object → Information Object, “PSAP - eCall Management Application” High Level Function → Application. One NAP element moved from `_later use` to `_later use/Information Object`.

### 3.4 Descriptions changed (15)

Most are typos. Rows marked ⚠ change the **content** – please confirm them explicitly, together with the content decisions below.

| | Element | Where | Before | After |
|---|---|---|---|---|
|  | (text box) | European Intelligent Transport Systems Framework Architecture | …Intelligent Transport Systems Framework **Architecture V5**  | …Intelligent Transport Systems Framework **Architecture**  |
|  | Truckparking Reference Architecture (SSTP) : 00_SSTP Landing Page | European Intelligent Transport Systems Framework Architecture | …Truckparking Reference Architecture **: 00_Truckparking**  | …Truckparking Reference Architecture **(SSTP) : 00_SSTP**  |
|  | User Architecture Template : New Architecture Subset Landing Page | European Intelligent Transport Systems Framework Architecture | …User Architecture Template : **National Body**  | …User Architecture Template : **New Architecture Subset**  |
|  | Content Consumer | NAP Reference Architecture | …tity using data listed in the Delegated **Regulations**  | …tity using data listed in the Delegated **Regulations This Generic Actor Role Content Consumer shall represent any interested entity in traffic and transport data and functions as a Terminat […]**  |
|  | Content Provider | NAP Reference Architecture | …on services: travel information service **provider**  | …on services: travel information service **provider This Generic Actor Role Content Provider shall represent any provider of traffic and transport data. The Content Provider describes this d […]**  |
| ⚠ | ITS_Service | FRAME Meta Model | …service as well as framework conditions. **The ITS Service is an architectural artifact that describes a value-added service provided by ITS actors in the field of transport, traffic, and mobil […]**  | …service as well as framework conditions. **The ITS Service is an architectural artifact that describes a value-added service provided by ITS actors to end-users. The added value is created by c […]**  |
| ⚠ | ITS_Vision | FRAME Meta Model | … (nothing)  | … **ITS Vision is the long-term objective and an aspirational goal for the future. The ITS Vision is shared by all ITS Stakeholders. It is a source of ins […]**  |
| ⚠ | Mission Statement | FRAME Meta Model | … **The ITS Mission statement formulates a clearly structured, overarching, long-term policy objective and the benefits for the defined ITS service deploy […]**  | … **ITS Mission Statement is a short statement that describes what is needed to be done by the ITS Stakeholders in the present to achieve the ITS Vision. […]**  |
| ⚠ | Stakeholder | FRAME Meta Model | …ITS Stakeholders are **usually non-IT decision makers, e.g., politicians, land-use planners, high-level managers, and others who usually have little or no knowledge of IT**  | …ITS Stakeholders are **organizations or individuals interested in the deployment, operation, or outcomes of ITS services. They can be directly or indirectly affected by the […]**  |
| ⚠ | 6.5.1.1 | Frame Repository | …d and traffic information accessible to **authorised**  | …d and traffic information accessible to **all**  |
| ⚠ | 6.5.1.2 | Frame Repository | …-urban road and traffic information for **authorised**  | …-urban road and traffic information for **all**  |
|  | F3.1.1 Provide Urban Traffic Management | Frame Repository | …l Function shall provide the facilities **needed**  | …l Function shall provide the facilities **needed to**  |
|  | F3.1.2 Provide Inter-urban Traffic Management | Frame Repository | …l Function shall provide the facilities **needed**  | …l Function shall provide the facilities **needed to**  |
|  | F3.1.1.5 Provide Urban Traffic Management Facilities | Frame Repository | …l Function shall provide the facilities **needed**  | …l Function shall provide the facilities **needed to**  |
| ⚠ | F3.1.1.14 Manage Urban Traffic Data | Frame Repository | …(1) The ability to manage the store of **Inter-urban Traffic Data. (2) The ability to collect data about traffic conditions (i.e. traffic flows, road segment use, journey times, etc.) in th […]**  | …(1) The ability to manage the store of **Urban Traffic Data. (2) The ability to collect data about traffic conditions (i.e. traffic flows, road segment use, journey times, etc.) in the urba […]**  |

- User Needs 6.5.1.1 and 6.5.1.2 (FRAME Repository and NAP RA): NAP data accessible to “authorised” users → to “all” users (issue #87, decided 7.11.2026).
- Meta-model: the definitions of ITS Service, Mission Statement and Stakeholder replaced and ITS Vision added (texts voted in issue #84).
- F3.1.1.14 Manage Urban Traffic Data: its description spoke of inter-urban traffic data; corrected to urban (website review).

**Content decisions in relationships (⚠, commit 56e6068, decided 7.11.2026):**

- #82: «adheres to» and «accepted by» between Roles and Agreements made consistent – a Role «adheres to» an Agreement, an Agreement is «accepted by» a Role (64 links in the NAP, eCall and other RAs).
- #85: Business Expectation «defines» ITS Service instead of Mission Statement (13 links removed, 12 added in the NAP, NB and C-ITS RAs).
- Content Consumer / Content Provider: the descriptions of the merged NAP actors were appended.

### 3.5 Added

- Elements (8): (text box) (User Architecture Template); (text box) (User Architecture Template); National Body Reference Architecture : National Body Landing Page (European Intelligent Transport Systems Framework Architecture); delivers (FRAME_Profile); delivers value to (FRAME_Profile); implements (FRAME_Profile); performs (FRAME_Profile); triggers (FRAME_Profile).
- Links (59): 32 in the toolbox profile (which stereotype may link to which); 12 Business Expectation «defines» ITS Service in the RAs (#85); 5 in the meta-model; 10 in the FRAME Repository (parents of 5 low-level functions, 2 for Freight Transport in the Context Diagram, 3 high-level parents of low-level flows).

## 4. Sample check (20 random changes)

Picked at random (seed 95), at least one from each category except C. For each: does the link *after* make sense? Element types are in brackets – the rules go by the type, and some names are misleading (see note).

| # | Cat. | Where | Before | After | Look at | OK? |
|---|---|---|---|---|---|---|
| 1 | A | FRAME Repository | 7.4.3.9 *(User Need)* «Servedby» F3.1.1.5.20 Output c&i to Drivers using Urban Roads *(Low Level Function)* | 7.4.3.9 *(User Need)* «served by» F3.1.1.5.20 Output c&i to Drivers using Urban Roads *(Low Level Function)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/functions/f3/1/1/5/20/) |  |
| 2 | A | FRAME Repository | 4.1.1.1 *(User Need)* «Servedby» F1.5.1 Check User's Rights *(Low Level Function)* | 4.1.1.1 *(User Need)* «served by» F1.5.1 Check User's Rights *(Low Level Function)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/functions/f1/5/1/) |  |
| 3 | A | FRAME Repository | 3.1.0.1 *(User Need)* «Servedby» F7.5.1 Manage Rules *(Low Level Function)* | 3.1.0.1 *(User Need)* «served by» F7.5.1 Manage Rules *(Low Level Function)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/functions/f7/5/1/) |  |
| 4 | B | FRAME Repository | fnap-mt_inputs *(High Level Data Flow)* «Componentof» fnap.cp-support_request *(Low Level Data Flow)* | fnap.cp-support_request *(Low Level Data Flow)* «component of» fnap-mt_inputs *(High Level Data Flow)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/data-flows/fnap-cp-support_request/) |  |
| 5 | B | FRAME Repository | mt.mpto_data_from_road_network_predictions *(High Level Data Flow)* «Componentof» mt.mpto_data_transfer *(Low Level Data Flow)* | mt.mpto_data_transfer *(Low Level Data Flow)* «component of» mt.mpto_data_from_road_network_predictions *(High Level Data Flow)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/data-flows/mt-mpto_data_transfer/) |  |
| 6 | B | C-ITS RA | FRAME_User_Need_Topic1 C-ITS System *(User Need Topic)* «Abstraction» 11.1.1.2 *(User Need)* | 11.1.1.2 *(User Need)* «belongs to» FRAME_User_Need_Topic1 C-ITS System *(User Need Topic)* | – |  |
| 7 | B | C-ITS RA | FRAME_User_Need_Topic4 IVIM Messages *(User Need Topic)* «Abstraction» 11.1.4.8 *(User Need)* | 11.1.4.8 *(User Need)* «belongs to» FRAME_User_Need_Topic4 IVIM Messages *(User Need Topic)* | – |  |
| 8 | D | FRAME Repository | fws-environment_data_for_PT *(Low Level Data Flow)* «Generalization» fws-mpto_inputs *(High Level Data Flow)* | fws-environment_data_for_PT *(Low Level Data Flow)* «component of» fws-mpto_inputs *(High Level Data Flow)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/data-flows/fws-environment_data_for_pt/) |  |
| 9 | D | FRAME Repository | 6.5.1.1 *(User Need)* «componentof» F3.6.4 Manage Metadata Retrieval *(Low Level Function)* | 6.5.1.1 *(User Need)* «served by» F3.6.4 Manage Metadata Retrieval *(Low Level Function)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/functions/f3/6/4/) |  |
| 10 | D | eCall RA | PSAP organisation *(Stakeholder)* «Realisation» Processing personal Data and protect individuals *(Requirement)* | PSAP organisation *(Stakeholder)* «defines» Processing personal Data and protect individuals *(Requirement)* | – |  |
| 11 | D | NAP RA | Data Requesting System *(Terminator)* «Usage» PDF Data to Data Requesting System *(Physical Data Flow)* | Data Requesting System *(Terminator)* «use» PDF Data to Data Requesting System *(Physical Data Flow)* | – |  |
| 12 | D | NAP RA | User Management Module *(Application)* «Usage» PDF Metadata and User Management *(Physical Data Flow)* | User Management Module *(Application)* «contains» PDF Metadata and User Management *(Physical Data Flow)* | – |  |
| 13 | D | C-ITS RA | C-ITS_Service_Added_Value, standard based station *(ITS Service Added Value)* «defines» Motorway operators and city public authorities *(Stakeholder)* | C-ITS_Service_Added_Value, standard based station *(ITS Service Added Value)* «delivers value to» Motorway operators and city public authorities *(Stakeholder)* | – |  |
| 14 | E | C-ITS RA | FRAME_User_Need_Service 3 Driving Comfort *(User Need Service)* «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages *(User Need Topic)* | FRAME_User_Need_Topic5 SPAT/MAP Messages *(User Need Topic)* «belongs to» FRAME_User_Need_Service 3 Driving Comfort *(User Need Service)* | – |  |
| 15 | F | FRAME Repository | 5.3.1.2 *(User Need)* «Servedby» F1.1 Set up Contract *(High Level Function)* | (none) | – |  |
| 16 | F | NAP RA | F3.6.4 Manage Metadata Retrieval *(Low Level Function)* «Dependency» NAP IT Provider (NIT) *(Role)* | (none) | – |  |
| 17 | F | FRAME Repository | F3.1.1.5 Provide Urban Traffic Management Facilities *(High Level Function)* «Association» F3.1.1.5.12 Prevent Access to Urban Zones *(Low Level Function)* | (none) | – |  |
| 18 | F | NAP RA | 6.5.1.5 *(User Need)* «belongsto» 6.5.1 National Access Point *(User Need Topic)* | (none) | – |  |
| 19 | G | National Body RA | (none) | Guideline for operation of National Bodies *(Business Expectation)* «defines» Fulfilling National Body activities and reliabilities according to ITS directive 2010/EU/40 *(ITS Service)* | – |  |
| 20 | G | FRAME Repository | (none) | flds-emergency_vehicle_location *(Low Level Data Flow)* «component of» From Location Data Source *(High Level Data Flow)* | [page](https://frame-its.github.io/FRAME-online/model/5.3/data-flows/flds-emergency_vehicle_location/) |  |


## 5. Last fixes (21.12.2026) and what is left

Preparing this summary showed links that broke the conventions but were not tested by `check.py`. They were fixed in commit e0288ed (script `tools/fixes/2026-12-21_repository_link_types.py`, report `reports/fix_2026-12-21_repository_link_types.md`) and `check.py` now tests them:

- 69 links Low-Level Function «belongs to» User Need (User Needs 9.10.1.8, 9.10.1.9 and the 9.11 group) → User Need «served by» Low-Level Function;
- User Need 5.3.1.2 (Incident Management) «served by» F1.1 Set up Contract (Electronic Payment) removed – 5.3.1.2 stays served by F2.1.2.1, F2.1.2.3, F2.1.2.5 and F5.11.7;
- mt.ptja_maintenance_information «served by» mt.ptja_data_transfer → «component of»;
- fd.hgvd-implement_route and td.hgvd-route_request_response «component of» F9.4 removed (they are «component of» their high-level flows and linked to F9.4.6 by IN/OUT);
- 7 plain UML Aggregations between data flows → «component of» (part → whole);
- 8 plain UML Associations high-level → low-level function removed: each low-level function already has its «component of» parent;
- diagram “DFD F3.1.2.14 Implement Inter-urban **Management Traffic** Strategy” renamed like the function.

New rules in `check.py` (errors in the FRAME Repository): a link between a function and a User Need is only User Need «served by» low-level function; «component of» never links a data flow to a function. Plain UML links between FRAME elements are reported as warnings.

Further fixes decided on 21.12.2026 (commit b257ac1, script `tools/fixes/2026-12-21_user_needs_once.py`):

- **every user-need element only once in the model:** the NAP RA copies of topic 6.5.1 and User Needs 6.5.1.1–6.5.1.8, the C-ITS RA copies of group 11 and its services 1–3 and the second group “11 C-ITS” in the FRAME Repository were merged into the FRAME Repository elements – their links moved, the diagrams of the reference architectures now show the FRAME Repository elements; a new `check.py` rule (un-once) keeps it so;
- “FRAME_User_Needs topic 6 Future Message” (C-ITS RA) gets the stereotype User Need Topic; the links between C-ITS topics, services and group are «belongs to» part → whole;
- ft-monitor_PT_Fleet_inputs «component of» ft-mpto_inputs and to-bridge_and_tunnel_outputs «component of» to-mt_outputs (checked in the diagrams).

After these fixes `check.py` reports 0 errors and 12 warnings (11 high-level flows not shown in any diagram, F6.5.8 without data flows). FRAME Online still shows the model before these commits; the sample links point only to changes that they did not touch. The C-ITS user needs keep their names (“FRAME_User_Need_Topic1 C-ITS System”, “FRAME_User_Need Service 1 Road Safety”) – renaming them is left for later.

## 6. Not covered by this summary

Changes that do not alter the architecture content, each described in the PR and in `reports/`:

- MDG technology V1.3 (`drafts/latest/toolbox/FRAME_Technology_V1.3.xml`, `reports/mdg_technology_V1.3.md`) embedded in the model; Quick Linker offers only FRAME relationships;
- diagrams: 114 obsolete diagram types replaced, composite diagrams of 51 high-level functions and functional areas, Freight Transport in the Context Diagram;
- landing pages (links to GitHub releases instead of frame-next.eu, the New Architecture Subset page);
- EA scripts stored in the model removed (none was current).

## 7. How to reply

Approve the PR on GitHub, or reply to the maintainers’ e-mail with “approve” or your comments – for a comment on the sample, give its number. Please reply by **6 January 2027**.

*How this summary was made:* a script compared the YAML exports of the two commits link by link (GUIDs); the categories, tables and the sample are generated from that comparison. The summary was checked against the exports by a second, independent pass.
