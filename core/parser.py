import json

def parse_alert(raw_alert: dict) -> dict:
    rule = raw_alert.get("rule", {})
    agent = raw_alert.get("agent", {})
    data = raw_alert.get("data", {})
    return {
        "timestamp": raw_alert.get("timestamp", "unknown"),
        "rule_id": rule.get("id", "unknown"),
        "rule_level": rule.get("level", 0),
        "description": rule.get("description", "No description"),
        "agent_name": agent.get("name", "unknown"),
        "src_ip": data.get("srcip", data.get("src_ip", "N/A")),
        "full_log": raw_alert.get("full_log", "")
    }

def load_alert_from_file(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)
