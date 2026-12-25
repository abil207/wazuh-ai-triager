import argparse
import json
import yaml
from core.parser import parse_alert, load_alert_from_file
from core.prompt_builder import build_triage_prompt
from core.llm_client import analyze_alert

def load_config(path: str = "config.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    parser = argparse.ArgumentParser(description="Local AI-Assisted Wazuh Alert Triager")
    parser.add_argument("--file", required=True, help="Path to Wazuh JSON alert file")
    parser.add_argument("--config", default="config.yaml", help="Path to config.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    raw_alert = load_alert_from_file(args.file)
    parsed = parse_alert(raw_alert)
    prompt = build_triage_prompt(parsed)

    print(f"[*] Sending alert (Rule {parsed['rule_id']}) to {config['ollama']['model']}...")
    triage = analyze_alert(
        prompt=prompt,
        url=config["ollama"]["url"],
        model=config["ollama"]["model"],
        timeout=config["ollama"]["timeout"]
    )

    print("\n=== AI Triage Result ===")
    print(json.dumps(triage, indent=2))

if __name__ == "__main__":
    main()
