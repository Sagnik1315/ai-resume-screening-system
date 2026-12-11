
from pydantic import BaseModel, Field
from typing import Optional


class JobRequirements(BaseModel):

    job_title: Optional[str] = None

    required_skills: list[str] = Field(
        default_factory=list
    )

    preferred_skills: list[str] = Field(
        default_factory=list
    )

    min_experience_years: Optional[float] = None

    required_education: list[str] = Field(
        default_factory=list
    )

    preferred_qualifications: list[str] = Field(
        default_factory=list
    )

    required_certifications: list[str] = Field(
        default_factory=list
    )

    responsibilities: list[str] = Field(
        default_factory=list
    )



# # from model.job_model import JobRequirements

# job = JobRequirements(
#     job_title="Java Developer",
#     required_skills=["Java", "SQL", "Spring Boot"],
#     preferred_skills=["AWS", "Docker"],
#     min_experience_years=2,
#     required_education=["B.Tech", "B.E."]
# )

# print(job.model_dump_json(indent=4))
