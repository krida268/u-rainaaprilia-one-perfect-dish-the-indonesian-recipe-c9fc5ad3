"""One Perfect Dish entry: Tempe Mendoan (Banyumas)."""

import os
from pathlib import Path

RECIPE = """Tempe Mendoan (Banyumas) — the fried tempeh you must not crisp
Serves 3 · 15 min. Pale, floppy, steaming: garlic-kencur batter on soft tempeh, sweet chili soy to dip.
Ingredients: 300 g tempeh (8 slices, 2-3 mm); 100 g wheat flour; 20 g rice flour; 160 ml water; 2 garlic cloves (6 g) and 1 cm kencur (3 g), pounded; 1 tsp coriander (2 g); 3/4 tsp salt (4 g); 2 spring onions (20 g), sliced; 500 ml oil; 60 ml kecap manis; 5 bird chilies, sliced; 1 shallot (15 g), sliced.
1. Whisk flours, water, garlic, kencur, coriander, salt to pouring-cream batter; stir in spring onion. Rest 5 min.
2. Heat oil to 180°C: shimmering, lazy bubbles round a test drop. Dip slices; drip off excess 3 sec.
3. Fry 2 at a time, 45-60 sec, till batter sets, still pale. Lift out floppy; drain 10 sec.
4. Mix kecap manis, chilies, shallot. Serve in 2 min, tempeh steaming, bending over sweet-hot dip.
Mendo means half-cooked: a crunch means failure — soft, warm, garlicky is the whole point.
"""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
