"""Midnight Pantry Rescue Recipe Cards (gate: 1..1000 chars).

600-950 chars ideal: ingredients, exact ratios, method, pro tip,
from cupboard staples only. Drafting notes:
- Dish: garlic-chili peanut noodles — every ingredient is a pantry
  resident, ratios are spoon-countable by a tired cook at 1 a.m.
- The starchy-water emulsion is the pro move that separates this
  from sad instant noodles; it gets the tip slot.
- Revision: times on every step, because midnight cooks do not
  estimate; one pan, one bowl, nothing to shop for.
"""
import hashlib, os, sys
TEXT = """Midnight Peanut Noodles (1 bowl, 8 minutes)
Pantry: 100g noodles, 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp chili crisp, 1 tsp sugar, 1 tsp vinegar, 1 garlic clove (or 1/2 tsp garlic powder), handful frozen peas.
Ratio to remember: 2 peanut : 1 soy : 1 hot water, by spoon.
1. Boil noodles 1 minute shy of the packet time; peas in for the last 60 seconds.
2. Meanwhile whisk peanut butter, soy, sugar, vinegar, chili, garlic in your eating bowl.
3. Ladle 4 tbsp of the hot noodle water into the bowl; whisk to a glossy sauce.
4. Drain noodles, toss through the sauce 30 seconds until every strand shines.
Pro tip: never drain away all the water — its starch is what makes the sauce cling instead of pool. Finish with extra chili crisp and eat straight from the bowl."""
LIMIT = 1000  # gate cap; card aimed at 600-950
def audit(text):
    return {"within_limit": 600 <= len(text) <= LIMIT, "ratio": "Ratio" in text,
            "tip": "Pro tip" in text, "steps": "1." in text and "4." in text}
def main(argv):
    checks = audit(TEXT)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        print(f"selftest ok chars={len(TEXT)} sha256={hashlib.sha256(TEXT.encode()).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
