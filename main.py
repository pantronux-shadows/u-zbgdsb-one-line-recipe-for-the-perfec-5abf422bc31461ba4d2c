import os
import sys

# Ensure local path is configured correctly per rule 98
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

recipe = "Boil thin Hakata noodles 45s in rich 16-hour pork bone broth seasoned with dark shoyu tare, top with torched chashu and pickled bamboo shoots, and float a frozen dashi-fat coin that melts gradually."

# Write locally for verification
with open("entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe)

# Write to /output for the grader
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)
except OSError:
    pass
