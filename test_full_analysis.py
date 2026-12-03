from analyzer import (
    extract_resume_skills,
    get_career_requirements,
    generate_learning_roadmap
)

from gap_analyzer import analyze_career_gap


sample_resume = """
Computer Science Student

Skills:
Python, SQL, Excel, Power BI, HTML, CSS, JavaScript.

Projects:
Built a student management system using Python and SQL.
Created a data visualization dashboard using Power BI.
"""


print("\n========== SKILLLENS ==========")

# STEP 1: Extract resume skills
print("\n1. ANALYSING RESUME...")

resume_skills = extract_resume_skills(sample_resume)

if "error" in resume_skills:
    print(resume_skills)
    raise SystemExit("Resume analysis failed.")

print(resume_skills)


# STEP 2: Get career requirements
career = input("\nEnter your target career: ")

print("\n2. ANALYSING CAREER REQUIREMENTS...")

career_requirements = get_career_requirements(career)

if "error" in career_requirements:
    print(career_requirements)
    raise SystemExit("Career analysis failed.")

print(career_requirements)


# STEP 3: Analyze skill gaps
print("\n3. GENERATING SKILL GAP REPORT...")

gap_report = analyze_career_gap(
    resume_skills,
    career_requirements
)


# STEP 4: Generate learning roadmap
print("\n4. GENERATING LEARNING ROADMAP...")

roadmap = generate_learning_roadmap(
    career,
    gap_report["missing_skills"]
)


# STEP 5: Display results
print("\n========== SKILL GAP REPORT ==========")

print("\nTarget Career:", gap_report["career"])

print("\nMatched Skills:")
print(gap_report["matched_skills"])

print("\nMissing Skills:")
print(gap_report["missing_skills"])

print("\nResume Evidence Coverage:",
      str(gap_report["match_percentage"]) + "%")


print("\n========== LEARNING ROADMAP ==========")

if "error" in roadmap:
    print(roadmap["error"])
else:
    for stage in roadmap["roadmap"]:
        print(f"\nSTAGE {stage['stage']}: {stage['title']}")
        print("Skills:", stage["skills_to_learn"])
        print("Objectives:", stage["learning_objectives"])
        print("Project:", stage["practice_project"])


print("\n========== SKILLLENS COMPLETE ==========")