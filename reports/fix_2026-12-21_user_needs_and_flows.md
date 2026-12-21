# User-need structure and last data-flow links (2026-12-21)

Script: `tools/fixes/2026-12-21_user_needs_and_flows.py`. Copies of FRAME Repository elements in the reference architectures are kept on purpose.

## 1. Duplicate user-need elements merged (1)

- “11 C-ITS” (User_Need_Group, second copy in Frame Repository) merged into the other one

## 2. Stereotypes corrected (4)

- “FRAME_User_Needs topic 6 Future Message” (C-ITS Reference Architecture): stereotype User_Need → User_Need_Topic
- “FRAME_User_Need_Service 2 Traffic Efficiency” (C-ITS Reference Architecture): stereotype User_Need → User_Need_Service
- “FRAME_User_Need Service 1 Road Safety” (C-ITS Reference Architecture): stereotype User_Need → User_Need_Service
- “11 C-ITS” (C-ITS Reference Architecture): stereotype User_Need → User_Need_Group

## 3. Links between user-need elements (29)

- FRAME_User_Need_Topic5 SPAT/MAP Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «belongs to» FRAME_User_Need_Topic5 SPAT/MAP Messages)
- FRAME_User_Need_Topic3 CAM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «belongs to» FRAME_User_Need_Topic3 CAM Messages)
- FRAME_User_Need_Topic2 DENM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «belongs to» FRAME_User_Need_Topic2 DENM Messages)
- FRAME_User_Need_Topic1 C-ITS System «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «belongs to» FRAME_User_Need_Topic1 C-ITS System)
- FRAME_User_Need_Topic4 IVIM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «belongs to» FRAME_User_Need_Topic4 IVIM Messages)
- FRAME_User_Need_Topic4 IVIM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» FRAME_User_Need_Topic4 IVIM Messages)
- FRAME_User_Need_Topic1 C-ITS System «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» FRAME_User_Need_Topic1 C-ITS System)
- FRAME_User_Need_Topic5 SPAT/MAP Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» FRAME_User_Need_Topic5 SPAT/MAP Messages)
- FRAME_User_Need_Topic2 DENM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» FRAME_User_Need_Topic2 DENM Messages)
- FRAME_User_Need_Topic3 CAM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» FRAME_User_Need_Topic3 CAM Messages)
- FRAME_User_Need_Topic5 SPAT/MAP Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages)
- FRAME_User_Need_Topic3 CAM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic3 CAM Messages)
- FRAME_User_Need Service 1 Road Safety «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need Service 1 Road Safety)
- FRAME_User_Need_Topic2 DENM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic2 DENM Messages)
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need_Topic1 C-ITS System «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic1 C-ITS System)
- FRAME_User_Need_Topic4 IVIM Messages «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic4 IVIM Messages)
- FRAME_User_Need_Topic4 IVIM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic4 IVIM Messages)
- FRAME_User_Need_Topic1 C-ITS System «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic1 C-ITS System)
- FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need_Service 2 Traffic Efficiency)
- FRAME_User_Need_Topic5 SPAT/MAP Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages)
- FRAME_User_Need_Topic2 DENM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic2 DENM Messages)
- FRAME_User_Need_Topic3 CAM Messages «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic3 CAM Messages)
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need_Topic4 IVIM Messages «belongs to» FRAME_User_Need_Service 3 Driving Comfort (was FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic4 IVIM Messages)
- FRAME_User_Need_Service 3 Driving Comfort «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need_Service 3 Driving Comfort)
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need_Service 3 Driving Comfort (was FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need_Topic1 C-ITS System «belongs to» FRAME_User_Need_Service 3 Driving Comfort (was FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic1 C-ITS System)
- FRAME_User_Need_Topic5 SPAT/MAP Messages «belongs to» FRAME_User_Need_Service 3 Driving Comfort (was FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages)

## 4. Data flows (decided 2026-12-21) (2)

- ft-monitor_PT_Fleet_inputs «component of» ft-mpto_inputs (was plain Assembly ft-mpto_inputs → ft-monitor_PT_Fleet_inputs)
- to-bridge_and_tunnel_outputs «component of» to-mt_outputs (was plain Aggregation)
