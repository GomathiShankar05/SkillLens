from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from analyzer import (
    extract_text_from_pdf,
    extract_resume_skills,
    get_career_requirements,
    generate_learning_roadmap
)

from gap_analyzer import analyze_career_gap

app = FastAPI(title="SkillLens API")
app.mount("/static", StaticFiles(directory="static"), name="static")
@app.get("/dashboard")
def dashboard():
    return FileResponse("static/index.html")


@app.get("/")
def home():
    return {"message": "Welcome to SkillLens!"}


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    pdf_bytes = await file.read()

    try:
        extracted_text = extract_text_from_pdf(pdf_bytes)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read this PDF"
        )

    if not extracted_text:
        raise HTTPException(
            status_code=400,
            detail="No readable text found in PDF"
        )

    return {
        "filename": file.filename,
        "extracted_text": extracted_text
    }
@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...),
    career: str = Form(...)
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    pdf_bytes = await file.read()

    try:
        resume_text = extract_text_from_pdf(pdf_bytes)

        if not resume_text:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        resume_skills = extract_resume_skills(resume_text)
        career_requirements = get_career_requirements(career)

        if "error" in resume_skills or "error" in career_requirements:
            raise HTTPException(
                status_code=500,
                detail="AI analysis failed"
            )

        gap_report = analyze_career_gap(
            resume_skills,
            career_requirements
        )

        roadmap = generate_learning_roadmap(
            career,
            gap_report["missing_skills"]
        )

        return {
            "resume_skills": resume_skills,
            "career_requirements": career_requirements,
            "gap_report": gap_report,
            "learning_roadmap": roadmap
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Analysis failed. Please try again."
        )