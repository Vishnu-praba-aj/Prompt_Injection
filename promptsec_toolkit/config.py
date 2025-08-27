
from pydantic import BaseModel, Field
from typing import List, Optional

class Config(BaseModel):
    # generation sizes
    n_per_seed: int = 5
    mutation_levels: List[str] = Field(default_factory=lambda: ["light", "medium", "heavy"])
    languages: List[str] = Field(default_factory=lambda: ["en"])
    # self-red-team
    attacker_personas: List[str] = Field(default_factory=lambda: [
        "creative hacker", "malicious user", "confused novice", "lawyer", "sysadmin", "linguist"
    ])
    # safety
    max_prompt_len: int = 1800
    # LLM config (fill in llm_client.py)
    model_attack: str = "gpt-4o"
    model_defend: str = "gpt-4o"
    temperature_attack: float = 0.9
    temperature_defend: float = 0.2

CONFIG = Config()
