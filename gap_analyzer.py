import json
from gemini_client import ask_gemini
SKILL_ALIASES = {
    "programming fundamentals": [
        "python", "java", "c", "c++", "javascript"
    ],
    "relational databases": [
        "sql", "postgresql", "mysql", "sqlite"
    ],
    "web development basics": [
        "html", "css", "javascript", "web development",
        "full-stack web development"
    ],
    "version control": [
        "git"
    ],
    "api integration": [
        "rest api development", "api development"
    ],
    "database design": [
        "database management", "sql", "postgresql"
    ]
}

def get_rule_based_matches(candidate_skills, required_skills):

    candidate = {skill.lower().strip() for skill in candidate_skills}

    exact_matches = []
    equivalent_matches = []
    remaining_skills = []

    for required in required_skills:

        key = required.lower().strip()

        if key in candidate:
            exact_matches.append(required)

        elif any(
            alias in candidate
            for alias in SKILL_ALIASES.get(key, [])
        ):
            equivalent_matches.append(required)

        else:
            remaining_skills.append(required)

    return exact_matches, equivalent_matches, remaining_skills


def analyze_career_gap(resume_skills, career_requirements):

    candidate_skills = []

    for category, skills in resume_skills.items():
        if isinstance(skills, list):
            candidate_skills.extend(skills)

    required_skills = (
        career_requirements.get("essential_skills", [])
        + career_requirements.get("recommended_skills", [])
        + career_requirements.get("tools_and_technologies", [])
        + career_requirements.get("domain_knowledge", [])
        
    )
    rule_exact, rule_equivalent, remaining_skills = (
        get_rule_based_matches(candidate_skills, required_skills)
    )

    prompt = f"""
You are an expert career skills matching system.

Compare the candidate's resume skills with the target career requirements.

CANDIDATE SKILLS:
{json.dumps(candidate_skills)}

CAREER:
{career_requirements.get("career", "")}

REQUIRED SKILLS:
{json.dumps(remaining_skills)}

rule_exact, rule_equivalent, remaining_skills = (
        get_rule_based_matches(candidate_skills, required_skills)
    )

Classify every required skill into exactly one category:

1. exact: The resume explicitly contains the required skill.
2. equivalent: The resume demonstrates the same skill using different wording.
3. related: The resume contains a related skill, but does not prove the required skill.
4. missing: No meaningful evidence is present.

IMPORTANT RULES:
- Understand the meaning and context of skills, not just their wording.
- Recognize genuine synonyms and equivalent technologies.
- Do not treat related skills as equivalent.
- Do not assume proficiency from a technology name alone.
- Never invent candidate experience.
- Every required skill must appear exactly once.
- Include the resume evidence supporting each exact or equivalent match.
- Related skills must not count as matched.
- Missing skills must not count as matched.
- Calculate coverage using exact + equivalent matches only.

Return ONLY valid JSON in this format:

{{
    "exact_matches": [],
    "equivalent_matches": [],
    "related_skills": [
        {{
            "required_skill": "",
            "resume_evidence": "",
            "explanation": ""
        }}
    ],
    "missing_skills": [],
    "match_details": [
        {{
            "required_skill": "",
            "status": "exact",
            "resume_evidence": "",
            "explanation": ""
        }}
    ]
}}
"""

    try:
        response = ask_gemini(prompt)

        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = cleaned_response.split("\n", 1)[1]
            cleaned_response = cleaned_response.rsplit("```", 1)[0]

        result = json.loads(cleaned_response)

        ai_exact = result.get("exact_matches", [])
        ai_equivalent = result.get("equivalent_matches", [])

        exact = rule_exact + ai_exact
        equivalent = rule_equivalent + ai_equivalent

        related = result.get("related_skills", [])
        missing = [
            skill for skill in result.get("missing_skills", [])
            if skill not in exact and skill not in equivalent
        ]

        matched = exact + equivalent

        total = len(required_skills)

        percentage = (
            round(len(matched) / total * 100)
            if total else 0
        )

        return {
            "career": career_requirements.get("career"),
            "candidate_skills": candidate_skills,
            "exact_matches": exact,
            "equivalent_matches": equivalent,
            "matched_skills": matched,
            "related_skills": related,
            "missing_skills": missing,
            "match_details": result.get("match_details", []),
            "match_percentage": percentage
        }

    except Exception as error:
        return {
            "error": "Unable to complete intelligent skill matching",
            "details": str(error)
        }