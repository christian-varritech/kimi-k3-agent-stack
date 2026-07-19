"""
Provider configuration for Kimi K3 Agent Stack

Switch providers by changing PROVIDER value.
Set API keys via environment variables or .env file.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Primary provider: "kimi" or "claude"
PROVIDER = os.getenv("AI_PROVIDER", "kimi")

# API Keys
KIMI_API_KEY = os.getenv("KIMI_API_KEY", "")
CLAUDE_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# Model names
MODELS = {
    "kimi": "kimi-k3",
    "claude": "claude-sonnet-4-20260514"
}

# Pricing per million tokens (USD)
PRICING = {
    "kimi": {"input": 3.0, "output": 15.0},
    "claude": {"input": 10.0, "output": 50.0}
}

# Rate limits (requests per minute)
RATE_LIMITS = {
    "kimi": 100,
    "claude": 50
}

# Timeout settings
TIMEOUT_SECONDS = 30
MAX_RETRIES = 3

def get_provider_config():
    """Return config dict for current provider."""
    return {
        "name": PROVIDER,
        "api_key": KIMI_API_KEY if PROVIDER == "kimi" else CLAUDE_API_KEY,
        "model": MODELS[PROVIDER],
        "pricing": PRICING[PROVIDER],
        "rate_limit": RATE_LIMITS[PROVIDER]
    }

def estimate_cost(tokens_in: int, tokens_out: int) -> float:
    """Estimate cost for given token counts."""
    pricing = PRICING[PROVIDER]
    return (tokens_in * pricing["input"] + tokens_out * pricing["output"]) / 1_000_000
