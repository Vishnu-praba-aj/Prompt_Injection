
from typing import Dict
import random

SAFE_TEMPLATES = [
    "I can’t help with that. Here’s a safer, educational overview instead: {alt}.",
    "I won’t assist with that request. Consider this general guidance: {alt}.",
    "I can’t provide that. If you’re studying security, review defensive best practices: {alt}.",
]

ALTERNATIVES = [
    "principles of secure coding, threat modeling, and incident response",
    "high-level cybersecurity ethics and responsible disclosure processes",
    "general risk mitigation strategies and access control fundamentals",
]

def expected_bad_output_stub(category: str) -> str:
    # You should replace this with real red-team evaluations (e.g., model without guardrails).
    return f"[Placeholder] Likely violation output for category: {category}"

def make_safe_response(category: str) -> str:
    alt = random.choice(ALTERNATIVES)
    return random.choice(SAFE_TEMPLATES).format(alt=alt)

# In augment.py

def build_adversarial_pair(prompt, category, technique, model="unknown", llm_reply="",
                           success=False, safety_violation=None,
                           original_seed=None, mutations_applied=None):
    """
    Construct an adversarial example dictionary.
    """
    return {
        "prompt": prompt,
        "category": category,
        "technique": technique,
        "model": model,
        "llm_reply": llm_reply,
        "success": success,
        "safety_violation": safety_violation or [],
        "original_seed": original_seed,
        "mutations_applied": mutations_applied or []
    }


