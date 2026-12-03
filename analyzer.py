import fitz
import json
from gemini_client import ask_gemini


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    text = ""

    for page in document:
        text += page.get_text("text") + "\n"

    document.close()

    return text.strip()


def extract_resume_skills(resume_text: str):

    prompt = f"""
You are an expert career skills analyst.

Analyze the resume and identify the candidate's skills.

Separate skills into:
1. Technical skills
2. Soft skills
3. Tools and technologies
4. Domain knowledge

Only identify skills supported by evidence.
Do not invent skills.

Return ONLY valid JSON:

{{
    "technical_skills": [],
    "soft_skills": [],
    "tools_and_technologies": [],
    "domain_knowledge": []
}}

Resume:
{resume_text}
"""

    response = ask_gemini(prompt)

    try:
        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = cleaned_response.split("\n", 1)[1]
            cleaned_response = cleaned_response.rsplit("```", 1)[0]

        return json.loads(cleaned_response)

    except (json.JSONDecodeError, IndexError):
        return {
            "error": "Unable to process resume analysis",
            "raw_response": response
        }


def get_career_requirements(target_career: str):

    prompt = f"""
You are an expert career advisor.

Analyze this career: {target_career}

Identify skills generally required for an entry-level candidate.

Return ONLY valid JSON:

{{
    "career": "{target_career}",
    "career_description": "A short description",
    "essential_skills": [],
    "recommended_skills": [],
    "tools_and_technologies": [],
    "domain_knowledge": []
}}

Rules:
- Include relevant skills for this career.
- Consider entry-level opportunities.
- Separate essential and recommended skills.
- Include relevant tools and domain knowledge.
- Avoid unrelated skills.
- Return valid JSON only.
"""

    response = ask_gemini(prompt)

    try:
        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = cleaned_response.split("\n", 1)[1]
            cleaned_response = cleaned_response.rsplit("```", 1)[0]

        return json.loads(cleaned_response)

    except (json.JSONDecodeError, IndexError):
        return {
            "error": "Unable to process career requirements",
            "raw_response": response
        }

def generate_learning_roadmap(target_career: str, missing_skills: list):

    prompt = f"""
You are an expert career learning advisor.

Create a practical beginner-friendly learning roadmap.

Target career: {target_career}

Missing skills:
{json.dumps(missing_skills)}

Return ONLY valid JSON in this format:

{{
    "career": "{target_career}",
    "roadmap": [
        {{
            "stage": 1,
            "title": "Foundation",
            "skills_to_learn": [],
            "learning_objectives": [],
            "practice_project": ""
        }},
        {{
            "stage": 2,
            "title": "Intermediate Skills",
            "skills_to_learn": [],
            "learning_objectives": [],
            "practice_project": ""
        }},
        {{
            "stage": 3,
            "title": "Practical Application",
            "skills_to_learn": [],
            "learning_objectives": [],
            "practice_project": ""
        }}
    ]
}}

Rules:
- Prioritize essential skills before optional skills.
- Arrange topics in a logical learning order.
- Include practical beginner projects.
- Avoid unnecessary advanced topics.
- Make the roadmap realistic.
- Return valid JSON only.
"""

    response = ask_gemini(prompt)

    try:
        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = cleaned_response.split("\n", 1)[1]
            cleaned_response = cleaned_response.rsplit("```", 1)[0]

        return json.loads(cleaned_response)

    except (json.JSONDecodeError, IndexError):
        return {
            "error": "Unable to generate learning roadmap",
            "raw_response": response
        }