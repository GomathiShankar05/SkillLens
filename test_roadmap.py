from analyzer import generate_learning_roadmap

missing_skills = [
    "Bookkeeping",
    "Basic Taxation",
    "QuickBooks",
    "Financial Statements",
    "Accounts Payable and Receivable"
]

result = generate_learning_roadmap(
    "Accountant",
    missing_skills
)

print("\n========== SKILLLENS LEARNING ROADMAP ==========")

if "error" in result:
    print(result)
else:
    for stage in result["roadmap"]:
        print(f"\nSTAGE {stage['stage']}: {stage['title']}")

        print("\nSkills to learn:")
        print(stage["skills_to_learn"])

        print("\nLearning objectives:")
        print(stage["learning_objectives"])

        print("\nPractice project:")
        print(stage["practice_project"])

print("\n========== ROADMAP COMPLETE ==========")