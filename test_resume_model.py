
from services.resume_matcher import match_skills
from services.resume_matcher import (
    match_skills,
    match_preferred_skills
)
required_skills = [
    "Java",
    "Python",
    "SQL",
    "Spring Boot"
]

candidate_skills = [
    "Java",
    "Python",
    "SQL",
    "MySQL"
]

result = match_skills(
    required_skills,
    candidate_skills
)

preferred_skills = [
    "Docker",
    "AWS",
    "Git"
]

candidate_skills = [
    "Java",
    "Python",
    "SQL",
    "Git"
]

result = match_preferred_skills(
    preferred_skills,
    candidate_skills
)

from services.resume_matcher import match_education

required_education = [
    "B.Tech",
    "M.Tech"
]

candidate_education = [
    {
        "degree": "B.Tech in Electronics and Communication Engineering"
    }
]

result = match_education(
    required_education,
    candidate_education
)

from services.resume_matcher import match_project_skills

required_skills = [
    "Python",
    "Java",
    "Docker",
    "SQL"
]

candidate_projects = [
    {
        "project_name": "AI Resume Screening",
        "technologies": ["Python", "SQL", "Groq"],
        "description": "Built an AI-powered resume screening application."
    },
    {
        "project_name": "Android Calculator",
        "technologies": ["Java", "XML"],
        "description": "Developed a calculator application."
    }
]

result = match_project_skills(
    required_skills,
    candidate_projects
)

from services.resume_matcher import match_experience

result = match_experience(
    required_years=2,
    candidate_years=0
)

from services.resume_matcher import match_certifications

required_certifications = [
    "AWS Certified Cloud Practitioner",
    "Azure Fundamentals",
    "Python Certification"
]

candidate_certifications = [
    "Azure Fundamentals",
    "Python Certification"
]

result = match_certifications(
    required_certifications,
    candidate_certifications
)

from model.resume_model import ResumeData
from model.job_model import JobRequirements
from services.resume_matcher import evaluate_candidate

resume_data = ResumeData(
    technical_skills=["Python", "Java", "SQL"],
    experience_years=0,
    education=[
        {
            "degree": "B.Tech in Electronics and Communication Engineering"
        }
    ],
    projects=[
        {
            "project_name": "AI Resume Screening",
            "technologies": ["Python", "SQL"],
            "description": "Built an AI-powered resume screening application."
        }
    ],
    certifications=["Azure Fundamentals"]
)

job_requirements = JobRequirements(
    required_skills=["Python", "Java", "Docker"],
    preferred_skills=["Git", "AWS"],
    required_education=["B.Tech"],
    min_experience_years=2,
    required_certifications=["Azure Fundamentals", "AWS Certification"]
)

result = evaluate_candidate(
    job_requirements,
    resume_data
)

print("\n========== CANDIDATE EVALUATION ==========\n")

from services.resume_matcher import calculate_category_score

score = calculate_category_score(
    matched=3,
    total=4,
    weight=40
)
from services.resume_matcher import calculate_overall_score

score_result = calculate_overall_score(
    result,
    job_requirements
)



print(result)
print("\n========== CANDIDATE EVALUATION SCORE ==========\n")
print("Weighted Score:", score) 
print("\n========== MATCH SCORE ==========\n")
print(score_result)
