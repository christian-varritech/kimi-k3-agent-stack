"""
Cost comparison benchmark: Kimi K3 vs Claude

Run this to see real cost differences for your workflows.
"""

import tiktoken
from config import PRICING

# Sample prompts representing common agent tasks
TASKS = {
    "code_review": {
        "description": "Code review (10K context)",
        "prompt": "Review this Python module for bugs, performance issues, and style violations. Consider edge cases, error handling, and maintainability. Suggest specific improvements with code examples.",
        "context_size": 10000,
        "expected_output": 2000
    },
    "refactor": {
        "description": "Full refactor (50K context)",
        "prompt": "Refactor this legacy codebase to use modern patterns. Split into modules, add type hints, improve testability, and document public APIs. Maintain backward compatibility where possible.",
        "context_size": 50000,
        "expected_output": 15000
    },
    "daily_agent": {
        "description": "Daily agent work (estimated)",
        "prompt": "Various tasks throughout the day: debugging, feature implementation, documentation, code reviews, architecture discussions.",
        "context_size": 500000,
        "expected_output": 200000
    }
}


def count_tokens(text: str) -> int:
    """Count tokens using GPT-4 tokenizer (close approximation)."""
    encoder = tiktoken.get_encoding("cl100k_base")
    return len(encoder.encode(text))


def calculate_cost(tokens_in: int, tokens_out: int, provider: str) -> float:
    """Calculate cost in USD for given token counts."""
    pricing = PRICING[provider]
    return (tokens_in * pricing["input"] + tokens_out * pricing["output"]) / 1_000_000


def run_benchmark():
    """Run cost comparison for all tasks."""
    print("=" * 70)
    print("KIMI K3 VS CLAUDE - COST COMPARISON BENCHMARK")
    print("=" * 70)
    print()
    
    total_kimi = 0
    total_claude = 0
    
    for task_id, task in TASKS.items():
        tokens_in = task["context_size"]
        tokens_out = task["expected_output"]
        
        kimi_cost = calculate_cost(tokens_in, tokens_out, "kimi")
        claude_cost = calculate_cost(tokens_in, tokens_out, "claude")
        savings = claude_cost - kimi_cost
        savings_pct = (savings / claude_cost) * 100 if claude_cost > 0 else 0
        
        total_kimi += kimi_cost
        total_claude += claude_cost
        
        print(f"Task: {task['description']}")
        print(f"  Input tokens:  {tokens_in:,}")
        print(f"  Output tokens: {tokens_out:,}")
        print(f"  Kimi K3:  ${kimi_cost:.2f}")
        print(f"  Claude:   ${claude_cost:.2f}")
        print(f"  Savings:  ${savings:.2f} ({savings_pct:.0f}% off)")
        print()
    
    print("-" * 70)
    print(f"TOTAL PER RUN:")
    print(f"  Kimi K3:  ${total_kimi:.2f}")
    print(f"  Claude:   ${total_claude:.2f}")
    print(f"  Savings:  ${total_claude - total_kimi:.2f} ({((total_claude - total_kimi) / total_claude * 100):.0f}% off)")
    print()
    
    # Monthly projection (22 working days)
    monthly_kimi = total_kimi * 22
    monthly_claude = total_claude * 22
    monthly_savings = monthly_claude - monthly_kimi
    
    print(f"MONTHLY PROJECTION (22 days):")
    print(f"  Kimi K3:  ${monthly_kimi:.2f}")
    print(f"  Claude:   ${monthly_claude:.2f}")
    print(f"  Savings:  ${monthly_savings:.2f}/month = ${monthly_savings * 12:.2f}/year")
    print("=" * 70)


if __name__ == "__main__":
    run_benchmark()
