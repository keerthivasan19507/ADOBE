"""Adobe Challenge 2 – Week 1 baseline assessment.
Run: python baseline_assessment.py
Answer honestly; the script saves your responses to baseline_results.json.
"""
import json
from datetime import datetime

print("ADOBE CHALLENGE 2 – WEEK 1 BASELINE")
print("Rate each area from 1 (beginner) to 5 (confident).")

areas = ["Programming fundamentals", "Problem-solving and logic", "Python basics"]
results = {"challenge": "Adobe Challenge 2", "week": 1, "recorded_at": datetime.now().isoformat(timespec="minutes"), "ratings": {}}

for area in areas:
    while True:
        try:
            rating = int(input(f"{area} (1-5): "))
            if 1 <= rating <= 5:
                results["ratings"][area] = rating
                break
            print("Enter a number from 1 to 5.")
        except ValueError:
            print("Please enter a number.")

questions = [
    ("q1_even_odd", "What condition checks whether n is even? (a) n % 2 == 0  (b) n / 2 == 0  (c) n + 2 == 0: "),
    ("q2_loop", "Which loop is commonly used to repeat over a known range? (a) if  (b) for  (c) break: "),
    ("q3_type", "What is the Python data type of 3.5? (a) int  (b) str  (c) float: "),
]
results["answers"] = {}
for key, prompt in questions:
    results["answers"][key] = input(prompt).strip().lower()

with open("baseline_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nSaved your actual responses to baseline_results.json.")
print("Keep this file as your baseline evidence.")
