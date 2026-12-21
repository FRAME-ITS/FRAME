# User needs only once in the model; last data-flow links (2026-12-21)

Script: `tools/fixes/2026-12-21_user_needs_once.py`.

## 1. User-need elements merged (14)

- “11 C-ITS” (User_Need_Group, second copy in the FRAME Repository) merged into the FRAME Repository User_Need_Group
- “6.5.1.1” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.2” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.3” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.4” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1 National Access Point  ” (User_Need_Topic, NAP Reference Architecture) merged into the FRAME Repository User_Need_Topic
- “6.5.1.5” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.8” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.6” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “6.5.1.7” (User_Need, NAP Reference Architecture) merged into the FRAME Repository User_Need
- “FRAME_User_Need_Service 3 Driving Comfort” (User_Need_Service, C-ITS Reference Architecture) merged into the FRAME Repository User_Need_Service
- “FRAME_User_Need_Service 2 Traffic Efficiency” (User_Need, C-ITS Reference Architecture) merged into the FRAME Repository User_Need_Service
- “FRAME_User_Need Service 1 Road Safety” (User_Need, C-ITS Reference Architecture) merged into the FRAME Repository User_Need_Service
- “11 C-ITS” (User_Need, C-ITS Reference Architecture) merged into the FRAME Repository User_Need_Group

## 2. Stereotype corrected (1)

- “FRAME_User_Needs topic 6 Future Message”: stereotype User Need → User Need Topic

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
- FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages: removed, «belongs to» exists
- FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic3 CAM Messages: removed, «belongs to» exists
- FRAME_User_Need Service 1 Road Safety «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need Service 1 Road Safety)
- FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic2 DENM Messages: removed, «belongs to» exists
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need Service 1 Road Safety (was FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic1 C-ITS System: removed, «belongs to» exists
- FRAME_User_Need Service 1 Road Safety «Abstraction» FRAME_User_Need_Topic4 IVIM Messages: removed, «belongs to» exists
- FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic4 IVIM Messages: removed, «belongs to» exists
- FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic1 C-ITS System: removed, «belongs to» exists
- FRAME_User_Need_Service 2 Traffic Efficiency «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need_Service 2 Traffic Efficiency)
- FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages: removed, «belongs to» exists
- FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic2 DENM Messages: removed, «belongs to» exists
- FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Need_Topic3 CAM Messages: removed, «belongs to» exists
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need_Service 2 Traffic Efficiency (was FRAME_User_Need_Service 2 Traffic Efficiency «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic4 IVIM Messages: removed, «belongs to» exists
- FRAME_User_Need_Service 3 Driving Comfort «belongs to» 11 C-ITS (was 11 C-ITS «Abstraction» FRAME_User_Need_Service 3 Driving Comfort)
- FRAME_User_Needs topic 6 Future Message «belongs to» FRAME_User_Need_Service 3 Driving Comfort (was FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Needs topic 6 Future Message)
- FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic1 C-ITS System: removed, «belongs to» exists
- FRAME_User_Need_Service 3 Driving Comfort «Abstraction» FRAME_User_Need_Topic5 SPAT/MAP Messages: removed, «belongs to» exists

## 4. Data flows (decided 2026-12-21) (2)

- ft-monitor_PT_Fleet_inputs «component of» ft-mpto_inputs (was plain Assembly ft-mpto_inputs → ft-monitor_PT_Fleet_inputs)
- to-bridge_and_tunnel_outputs «component of» to-mt_outputs (was plain Aggregation)
