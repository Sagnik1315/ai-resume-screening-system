
import os
import json

from groq import Groq
from dotenv import load_dotenv

from model.job_model import JobRequirements


# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_job_requirements(jd_text):

    prompt = f"""
    You are an expert HR recruitment assistant.

    Analyze the following Job Description.

    Extract the information using this JSON structure:

    {{
        "job_title": null,
        "required_skills": [],
        "preferred_skills": [],
        "min_experience_years": null,
        "required_education": [],
        "preferred_qualifications": [],
        "required_certifications": [],
        "responsibilities": []
    }}

    Rules:
    1. Do not invent information.
    2. Separate mandatory skills from preferred skills.
    3. If experience is not mentioned, return null.
    4. Experience must be a numeric value in years.
    5. If information is unavailable, use null or an empty list.
    6. Do not assume a degree is compulsory unless the JD says so.
    7. Return only valid JSON.

    JOB DESCRIPTION:

    {jd_text}
    """

    # Send JD to Groq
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

    # Get AI response
    result = response.choices[0].message.content

    # Convert JSON string into Python dictionary
    job_data = json.loads(result)

    # Validate using Pydantic
    validated_job = JobRequirements(**job_data)

    return validated_job
