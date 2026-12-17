import csv
import os
import random

random.seed(42)
TOPICS = {
    "machine learning": ["model pruning", "imbalanced classification"],
    "natural language processing": ["text summarisation", "Tamil sentiment analysis"],
    "computer vision": ["defect detection", "traffic sign recognition"],
    "internet of things": ["soil moisture sensing", "smart metering"],
    "cybersecurity": ["phishing detection", "intrusion detection"],
    "renewable energy": ["solar output forecasting", "battery scheduling"],
    "VLSI": ["low-power SRAM design", "compute-in-memory"],
    "healthcare": ["ECG screening", "patient triage"],
}
VENUES = ["Synthetic Computing Forum", "Demo Systems Workshop", "Sample Engineering Journal"]

rows = []
for i in range(60):
    area = list(TOPICS)[i % len(TOPICS)]
    task = random.choice(TOPICS[area])
    gain = random.randint(3, 25)
    rows.append([
        f"A Study of {task.title()}, Case {i + 1}",
        f"This synthetic study in {area} addresses {task}. We build a lightweight method "
        f"and test it on simulated data. Results show a {gain} percent improvement over "
        f"a simple baseline, with limits on small samples.",
        "" if i % 9 == 0 else f"{area}; {task}",
    ])

# Edge case: outside the default taxonomy
rows.append(["Glaze Colours in Imaginary Medieval Pottery",
             "This fictional study compares glaze colours on invented medieval bowls and "
             "discusses kiln temperature, clay sources and local craft customs.", ""])
# Edge case: very long abstract
rows.append(["An Extended Report on Smart Irrigation",
             "This synthetic internet of things study monitors soil and weather to plan "
             "irrigation for a simulated farm. " * 40, "irrigation; sensors"])

os.makedirs("data", exist_ok=True)
with open("data/paper_abstracts.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["paper_id", "title", "year", "venue", "abstract", "keywords"])
    for n, (title, abstract, keywords) in enumerate(rows, 1):
        writer.writerow([f"P{n:03}", title, random.randint(2020, 2026),
                         random.choice(VENUES), abstract, keywords])
print(f"Wrote {len(rows)} rows")
