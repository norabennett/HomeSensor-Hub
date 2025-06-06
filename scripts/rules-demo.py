from pathlib import Path
from hshub.rules import Rule, evaluate
from hshub.storage import JSONLStore

if __name__ == "__main__":
    store = JSONLStore(Path(".data"))
    rules = [Rule(kind="temp", op=">", threshold=28.0)]
    hits = evaluate(rules, store.tail(100))
    for r, rd in hits:
        print(f"Rule {r.kind}{r.op}{r.threshold} matched: {rd}")

