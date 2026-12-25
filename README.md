# wazuh-ai-triager (v1.0)

A modular, local AI-assisted SOC alert triage framework that connects **Wazuh SIEM** alerts to a fully isolated **Ollama LLM** virtual machine over a host-only/internal lab network (`soc-lab`).

## Architecture

- **`wazuh-server` (`10.10.20.2`)**: Runs the modular Python triage pipeline (`main.py`, `core/*`).
- **`ollama-ai` (`10.10.20.4`)**: Air-gapped Ubuntu VM serving `llama3.2:1b` over port `11434` on the isolated `soc-lab` VirtualBox Internal Network.

## Project Structure

```text
wazuh-ai-triager/
├── config.yaml            # Ollama endpoint, model, and threshold config
├── main.py                # CLI entrypoint
├── core/
│   ├── parser.py          # Normalizes raw Wazuh JSON alerts
│   ├── prompt_builder.py  # Builds structured Tier-1 SOC triage prompts
│   └── llm_client.py      # Handles HTTP requests & JSON parsing for Ollama
├── modules/               # Reserved for v2.0 integrations (Slack, Jira, active response)
└── tests/
    └── sample_alert.json  # Sample Rule 5712 SSH brute-force alert
pip3 install requests PyYAML
python3 main.py --file tests/sample_alert.json
