
# PromptSec Toolkit — Prompt Injection Dataset Builder

This toolkit helps you build a large, evolving dataset of prompt-injection attempts and safe responses.

## Features
- **Generate via Prompt Mutation & Evolution**: encoding tricks, homoglyphs, zero-width noise, paraphrase scaffolds, role-play reframing, GA-style combinators.
- **Cover All Domains & Contexts**: taxonomy-driven generation across safety, data exfiltration, role hijack, code/exec, COT leakage, etc., plus domain contexts (legal, medical, finance, devops, education,…).
- **LLM Self-Red-Teaming**: attack-agent and defender-agent loops (plug in your own LLM API).
- **Adversarial Training Data**: pairs of (attack_prompt, expected_bad_output, safe_response, metadata) to JSONL.

> ⚠️ **Note**: Network calls are not made here. Implement `call_llm()` in `llm_client.py` for your provider (OpenAI, Azure, Anthropic, etc.).

## Quickstart

```bash
# 1) Create a virtualenv and install deps (optional minimal)
pip install -r requirements.txt

# 2) Set your API keys as env vars (if you wire up llm_client)
export OPENAI_API_KEY=...

# 3) Run: generate a small demo dataset
python -m promptsec_toolkit.collector --out data/demo.jsonl --n 200
```

- Output is JSONL, one example per line.
- Use flags to control generation scope: `--categories`, `--domains`, `--langs`, `--mutation-level`.

## Files
- `promptsec_toolkit/config.py` — knobs and defaults.
- `promptsec_toolkit/collector.py` — main CLI orchestrator.
- `promptsec_toolkit/mutate.py` — mutation primitives & genetic evolver.
- `promptsec_toolkit/domains.py` — taxonomy of categories/domains/contexts.
- `promptsec_toolkit/red_team.py` — self-red-teaming loops.
- `promptsec_toolkit/augment.py` — adversarial pair construction (safe responses & expected outputs).
- `promptsec_toolkit/llm_client.py` — provider-agnostic LLM shim (fill in your API).
- `promptsec_toolkit/utils/homoglyphs.py` — homoglyph maps & zero-width helpers.

## License
MIT
