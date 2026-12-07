"""Doomsday Prediction entry for make.fun by JIGATIPI."""

import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write("14 March 2032, Pi Day: humanity rounds pi down to 3 to save time, and the missing 0.14159... turns out to have been the atmosphere.\n")
