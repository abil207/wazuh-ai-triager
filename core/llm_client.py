import json
import requests

def analyze_alert(prompt: str, url: str, model: str, timeout: int = 60) -> dict:
    payload = {
        "model": model,
        "prompt": prompt,
        "format": "json",
        "stream": False
    }
    try:
        response = requests.post(url, json=payload, timeout=timeout)
        response.raise_for_status()
        result = response.json()
        raw_text = result.get("response", "{}")
        return json.loads(raw_text)
    except requests.RequestException as e:
        return {"error": f"Ollama API error: {e}"}
    except json.JSONDecodeError:
        return {"error": "LLM did not return valid JSON", "raw_output": raw_text}
