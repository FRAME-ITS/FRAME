# Model check – FRAME.qea

**0 errors, 18 warnings**

| Rule | Related issue | Errors | Warnings |
|---|---|---|---|
| duplicate |  | 0 | 1 |
| function-flows |  | 0 | 1 |
| uml-link |  | 0 | 5 |
| unused-flow | #76 | 0 | 11 |

## Warnings

<details><summary><b>duplicate</b> (1)</summary>

- 2× User_Need_Group **11 C-ITS** in the FRAME Repository

</details>

<details><summary><b>function-flows</b> (1)</summary>

- Low_Level_Function **F6.5.8 Enable Final Approval of Trip Plan** (Frame Repository) has no IN and OUT data flows

</details>

<details><summary><b>uml-link</b> (5)</summary>

- plain UML Abstraction User_Need_Group **11 C-ITS** (Frame Repository) → FRAME_User_Need Service 1 Road Safety: FRAME elements are linked by FRAME relationships
- plain UML Abstraction User_Need_Group **11 C-ITS** (Frame Repository) → FRAME_User_Need_Service 2 Traffic Efficiency: FRAME elements are linked by FRAME relationships
- plain UML Abstraction User_Need_Group **11 C-ITS** (Frame Repository) → FRAME_User_Need_Service 3 Driving Comfort: FRAME elements are linked by FRAME relationships
- plain UML Aggregation High_Level_Data_Flow **to-bridge_and_tunnel_outputs** (Frame Repository) → to-mt_outputs: FRAME elements are linked by FRAME relationships
- plain UML Assembly High_Level_Data_Flow **ft-mpto_inputs** (Frame Repository) → ft-monitor_PT_Fleet_inputs: FRAME elements are linked by FRAME relationships

</details>

<details><summary><b>unused-flow</b> (11)</summary>

- High_Level_Data_Flow **fes-psef_inputs** (Frame Repository) is not shown in any diagram
- High_Level_Data_Flow **mpto_route_data_for_planning_&_reports** (Frame Repository) is not shown in any diagram
- High_Level_Data_Flow **mpto_service_&_scheduling_data** (Frame Repository) is not shown in any diagram
- High_Level_Data_Flow **tes-psef_outputs** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **fesp.bsp-bookable_service_information** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **mffo_new_FTEP_data** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **pepf_contract_RF** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **pepf_illegal_action_notification_DPV** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **pscs_static_bus_lane_data** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **tesp.bsp-request_bookable_service_information** (Frame Repository) is not shown in any diagram
- Low_Level_Data_Flow **to.tio-current_other_travel_data** (Frame Repository) is not shown in any diagram

</details>

