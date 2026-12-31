# Hazard and product category coding

The API can return a full sentence in Hazards[].Name and blank Products[].Type or CategoryID. Do not rank every unique sentence or silently discard blanks. Derive a documented categorical bridge using the rules below. Keep only short factual labels in submitted outputs; use RecallID and URL as evidence. Multiple hazard codes per recall are permitted.

| Code | Assign when explicitly mentioned in hazard field |
|---|---|
| FIRE_THERMAL | fire, overheating, burns or thermal hazard |
| ELECTRICAL | shock, electrocution or electrical hazard |
| CHOKING_INGESTION | choking, ingestion or swallowing |
| FALL_TIP_OVER | falls, tip-over or instability |
| ENTRAPMENT_STRANGULATION | entrapment or strangulation |
| CUT_IMPACT | cuts, lacerations, impact or blunt injury hazard |
| CHEMICAL_EXPOSURE | toxic substance, chemical exposure or poisoning |
| OTHER | explicitly described hazard not covered above |
| UNKNOWN | hazard field absent or too ambiguous to classify |

Assign only where supported; use a review flag for ambiguous text. Record code, RecallID and rule in `data/processed/recall_hazard_bridge.csv` with header `recall_id,hazard_code,rule,evidence_url,review_flag`. Use distinct IDs by code. For product categories first use Type or CategoryID if populated; if not, make a reproducible broad mapping from product names (e.g. furniture, toys/children, electrical/electronics, clothing, tools/equipment, household, other, unknown). Record mapping rationale in `data/processed/recall_category_bridge.csv` with header `recall_id,category,rule,evidence_url,review_flag`. Use Unknown for unsupported cases; manually review ambiguous cases. Report coverage and the classifications' limitations. Do not retain injury, contact or image fields.
