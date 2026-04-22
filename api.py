from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import PyPDF2
import io
import json
from openai import OpenAI
import datetime

app = FastAPI()

GROQ_API_KEY = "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"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def extract_text_from_pdf(pdf_bytes):
    reader = PyPDF2.PdfReader(io.BytesIO(pdf_bytes))
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text

@app.post("/analyze")
async def analyze_resume(resume: UploadFile = File(...), job_description: str = Form(...)):
    try:
        pdf_bytes = await resume.read()
        resume_text = extract_text_from_pdf(pdf_bytes)
        
        current_year = datetime.datetime.now().year
        
        prompt = f"""
        You are an expert career counselor. The current year is {current_year}.
        Compare the Resume with the Job Description. Calculate if there is a career gap up to {current_year}.
        Resume: {resume_text}
        Job Description: {job_description}
        
        Return your analysis EXACTLY in this JSON format:
        {{
            "missing_skills": ["skill1", "skill2"],
            "suggested_projects": ["Project 1: description"],
            "learning_roadmap": ["Step 1: detail"],
            "recommended_courses": ["Course 1 name"],
            "career_gap_analysis": {{
                "gap_found": "State if a gap was found or 'No gap found'.",
                "how_to_explain_it": ["Advice 1", "Advice 2"]
            }}
        }}
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            response_format={ "type": "json_object" },
            messages=[
                {"role": "system", "content": "You are a helpful career AI that outputs strictly in JSON."},
                {"role": "user", "content": prompt}
            ]
        )
        
        ai_result = json.loads(response.choices[0].message.content)
        return {"status": "success", "analysis": ai_result}

    except Exception as e:
        return {"status": "error", "message": str(e)}

# --- NEW CODE: This tells Python to show your website ---
@app.get("/", response_class=HTMLResponse)
async def serve_website():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()