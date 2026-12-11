
import re
from pydantic import BaseModel, Field,field_validator
from typing import Optional


class Education(BaseModel):
    degree: Optional[str] = None
    institution: Optional[str] = None
    graduation_year: Optional[int] = None
    cgpa: Optional[float] = None

    @field_validator("cgpa", mode="before")
    @classmethod
    def clean_cgpa(cls, value):

        if value is None:
            return None

        if isinstance(value, str):
            match = re.search(r"\d+(?:\.\d+)?", value)

            if match:
                return float(match.group())

        return value



class Project(BaseModel):
    project_name: Optional[str] = None
    technologies: list[str] = Field(default_factory=list)
    description: Optional[str] = None


class ResumeData(BaseModel):

    candidate_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

    professional_summary: Optional[str] = None

    education: list[Education] = Field(
        default_factory=list
    )

    technical_skills: list[str] = Field(
        default_factory=list
    )

    experience_years: Optional[float] = None

    work_experience: list[str] = Field(
        default_factory=list
    )

    projects: list[Project] = Field(
        default_factory=list
    )

    certifications: list[str] = Field(
        default_factory=list
    )

    achievements: list[str] = Field(
        default_factory=list
    )

    languages: list[str] = Field(
        default_factory=list
    )
