import csv
import os

FILE = "reviews.csv"

def add_review():
    question = input("Question you asked the AI: ")
    verdict = input("Was the answer correct? (y/n): ").strip().lower()
    while verdict not in ("y", "n"):
        verdict = input("Type y or n: ").strip().lower()
    reason = input("Why? (how did you check it): ")
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([question, verdict, reason])
    print("Saved.")

def show_summary():
    if not os.path.exists(FILE):
        print("No reviews yet.")
        return
    with open(FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    wrong = [r for r in rows if r[1] == "n"]
    print(f"Reviewed: {len(rows)} | Wrong answers: {len(wrong)}")
    for question, _, reason in wrong:
        print("-", question, "->", reason)

while True:
    choice = input("\n1 Add review  2 Summary  3 Exit: ").strip()
    if choice == "1":
        add_review()
    elif choice == "2":
        show_summary()
    elif choice == "3":
        break
