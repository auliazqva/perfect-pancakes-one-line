import os
from pathlib import Path

LINE = (
    "Mix 1c flour+¾c buttermilk,1tsp baking powder,¼tsp soda,½tsp salt,"
    "1Tbsp sugar,1 yolk,1½Tbsp melted butter; rest lumpy 10min, fold "
    "stiff white, fry ¼c med-low till bubbles pop, flip once, never press."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
print(len(LINE), LINE)
