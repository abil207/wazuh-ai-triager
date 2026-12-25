import json

def build_triage_prompt(parsed_alert: dict) -> str:
    return f"""You are a Tier-1 SOC Analyst. Analyze the following Wazuh security alert and respond ONLY with a valid JSON object matching this exact schema:
{{
  "severity_score": <integer 1-10>,
  "mitre_technique_id": "<e.g., T1110.001 or Unknown>",
  "mitre_tactic": "<e.g., Credential Access or Unknown>",
  "summary": "<one concise sentence explaining what happened>",
  "recommended_action": "<one concise containment or investigation step>"
}}

Alert Data:
{json.dumps(parsed_alert, indent=2)}
"""
