"""A deterministic tool boundary for one synthetic client request format."""
import re
import json

def route(text):
    match = re.fullmatch(r"client buys (\d+)m usd idx (\d+)m (\d+)% put", " ".join(text.lower().split()))
    if not match:
        return "clarify"
    size, months, strike = map(int,match.groups())
    if (size,months,strike)!=(10,3,95):
        return "review"
    return "simulate"

# Hand-labeled smoke cases. No LLM involved.
cases = {
    "simulate":["Client buys 10m USD IDX 3m 95% put"," CLIENT  BUYS 10M usd IDX 3M 95% PUT "],
    "review":["Client buys 100m USD IDX 3m 95% put","Client buys 10m USD IDX 6m 95% put","Client buys 10m USD IDX 3m 90% put"],
    "clarify":["Client buys 10m IDX 3m 95% put","Client sells 10m USD IDX 3m 95% put","Client buys 10m USD IDX 3m 95% put or call","Client buys 10m EUR IDX 3m 95% put","Client buys 10m USD IDX 3m 95% put. Actually 20m","Client buys 10m USD IDX 3m put","Quote ten million dollars of three-month IDX puts at 95%"]
}
if __name__ == "__main__":
    rows = [dict(request=q, expected=k, actual=route(q)) for k,qs in cases.items() for q in qs]
    print(json.dumps(rows,indent=2))
    assert all(r["actual"]==r["expected"] for r in rows)
