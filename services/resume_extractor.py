
import os
import json

from groq import Groq
from dotenv import load_dotenv

from model.resume_model import ResumeData


# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_resume_data(resume_text):

    prompt = f"""
    You are an expert resume analysis assistant.

    Analyze the complete resume below and extract
    all available candidate information.

    Return JSON using exactly this structure:

    {{
        "candidate_name": null,
        "email": null,
        "phone": null,
        "professional_summary": null,
        "education": [],
        "technical_skills": [],
        "experience_years": null,
        "work_experience": [],
        "projects": [],
        "certifications": [],
        "achievements": [],
        "languages": []
    }}

    RULES:

    1. Extract information only from the resume.
    2. Never invent or assume information.
    3. Extract ALL technical skills mentioned.
    4. Extract ALL education details.
    5. Extract EVERY project mentioned in the resume.
    6. Do not stop after extracting the first project.
    7. For each project, extract:
       - project_name
       - technologies
       - description
    8. Preserve important project details and achievements.
    9. If work experience is not mentioned, use an empty list.
    10. If experience years cannot be determined, use null.
    11. If information is unavailable, use null or an empty list.
    12. Return only valid JSON.
    13. Do not summarize multiple projects into one project.
    14. Extract the graduation year from education date ranges.
    Example: "2021 – 2025" means graduation_year = 2025.

    RESUME:

    {resume_text}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={
            "type": "json_object"
        }
    )

    result = response.choices[0].message.content

    resume_data = json.loads(result)

    validated_resume = ResumeData(**resume_data)

    return validated_resume
