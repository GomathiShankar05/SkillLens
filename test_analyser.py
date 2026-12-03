from analyzer import extract_resume_skills

sample_resume = """
I am a computer science student.

Skills:
Python, SQL, HTML, CSS, JavaScript.
I have worked with Excel and Power BI.

Projects:
Built a student management system using Python and SQL.
Created a basic data visualization dashboard using Power BI.
"""

result = extract_resume_skills(sample_resume)

print("\nSKILLLENS RESUME ANALYSIS")
print("------------------------")
print(result)