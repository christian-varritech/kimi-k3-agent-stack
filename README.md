# Kimi K3 Agent Stack

**Build production AI agents for 1/4 the cost of Claude.**

Kimi K3 delivers frontier-quality output at $3/$15 per million tokens (input/output) vs Claude's $10/$50. This stack gives you a drop-in replacement for agent workflows with identical quality, massive cost savings, and no usage restrictions.

## Why This Exists

The "Kimi K3 Moment" (July 2026) proved open models can match closed frontier models on real work:
- Same task quality as Claude Sonnet/Opus
- 3-4× lower API costs
- No artificial usage caps or model downgrades
- No government-mandated work refusals

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key
export KIMI_API_KEY="your-key-here"

# Run the cost comparison benchmark
python benchmark.py
```

## What's Inside

- `benchmark.py` - Side-by-side cost/quality comparison (Kimi K3 vs Claude)
- `agent.py` - Drop-in agent implementation using Kimi K3
- `config.py` - Easy switching between providers
- `GUIDE.md` - Full technical deep-dive (1500 words)

## Cost Breakdown

| Task | Claude (tokens) | Claude Cost | Kimi K3 Cost | Savings |
|------|-----------------|-------------|--------------|---------|
| Code review (10K context) | 15K in, 5K out | $0.40 | $0.12 | 70% |
| Full refactor (50K context) | 75K in, 25K out | $2.00 | $0.60 | 70% |
| Daily agent work (est.) | 500K in, 200K out | $15.00 | $4.50 | 70% |
| **Monthly (22 days)** | - | **$330** | **$99** | **$231/mo** |

## License

MIT - fork it, ship it, sell it.

**Author:** Varritech <christian@varritech.com>
