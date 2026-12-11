
import re


# ==========================================
# 1. SKILL NORMALIZATION
# ==========================================

def normalize_skill(skill):
    """
    Normalize skill names so equivalent phrases
    can be compared.

    Example:
    Python programming -> python
    Python             -> python
    """

    skill = skill.lower().strip()

    # Remove generic words that don't change the skill
    skill = re.sub(
        r"\b(programming|programming language|language)\b",
        "",
        skill
    )

    # Normalize punctuation and extra spaces
    skill = re.sub(r"[^a-z0-9+#.]", " ", skill)
    skill = re.sub(r"\s+", " ", skill)

    return skill.strip()


def contains_skill(text, skill):
    """
    Check whether a skill appears as a complete phrase.
    Avoids matching Java inside JavaScript.
    """

    normalized_text = normalize_skill(text)
    normalized_skill = normalize_skill(skill)

    if not normalized_skill:
        return False

    pattern = (
        r"(?<![a-z0-9+#])"
        + re.escape(normalized_skill)
        + r"(?![a-z0-9+#])"
    )

    return bool(re.search(pattern, normalized_text))


# ==========================================
# 2. REQUIRED SKILLS
# ==========================================

def match_skills(required_skills, candidate_skills):

    candidate_skills_normalized = {
        normalize_skill(skill)
        for skill in candidate_skills
    }

    matched = []
    missing = []

    for skill in required_skills:

        if normalize_skill(skill) in candidate_skills_normalized:
            matched.append(skill)
        else:
            missing.append(skill)

    return {
        "matched": matched,
        "missing": missing
    }


def match_required_skill_evidence(
    required_skills,
    candidate_skills,
    candidate_projects
):
    """
    Match required skills using:
    1. Technical skills
    2. Project technologies and descriptions
    """

    candidate_skill_set = {
        normalize_skill(skill)
        for skill in candidate_skills
    }

    project_text = ""

    for project in candidate_projects:

        if isinstance(project, dict):
            technologies = project.get("technologies", [])
            description = project.get("description") or ""
        else:
            technologies = project.technologies
            description = project.description or ""

        project_text += " " + " ".join(technologies)
        project_text += " " + description

    matched = []
    missing = []
    evidence = {}

    for skill in required_skills:

        normalized_skill = normalize_skill(skill)
        sources = []

        if normalized_skill in candidate_skill_set:
            sources.append("Technical Skills")

        if contains_skill(project_text, skill):
            sources.append("Projects")

        if sources:
            matched.append(skill)
            evidence[skill] = sources
        else:
            missing.append(skill)

    return {
        "matched": matched,
        "missing": missing,
        "evidence": evidence
    }


# ==========================================
# 3. PREFERRED SKILLS
# ==========================================

def match_preferred_skills(preferred_skills, candidate_skills):

    return match_skills(preferred_skills, candidate_skills)


# ==========================================
# 4. EDUCATION
# ==========================================

def match_education(required_education, candidate_education):

    candidate_degrees = []

    for education in candidate_education:

        if isinstance(education, dict):
            degree = education.get("degree")
        else:
            degree = education.degree

        if degree:
            candidate_degrees.append(normalize_skill(degree))

    matched = []
    missing = []

    for required_degree in required_education:

        required_normalized = normalize_skill(required_degree)

        # Example:
        # Required: B.Tech in any engineering discipline
        # Candidate: B.Tech
        #
        # Both should match.

        degree_matched = False

        for candidate_degree in candidate_degrees:

            if contains_skill(candidate_degree, required_normalized):
                degree_matched = True
                break

            if (
                "b.tech" in required_normalized
                and contains_skill(candidate_degree, "b.tech")
            ):
                degree_matched = True
                break

            if (
                "b.e." in required_normalized
                and contains_skill(candidate_degree, "b.e.")
            ):
                degree_matched = True
                break

        if degree_matched:
            matched.append(required_degree)
        else:
            missing.append(required_degree)

    return {
        "matched": matched,
        "missing": missing
    }


# ==========================================
# 5. PROJECT SKILLS
# ==========================================

def match_project_skills(required_skills, candidate_projects):

    project_text = ""

    for project in candidate_projects:

        if isinstance(project, dict):
            technologies = project.get("technologies", [])
            description = project.get("description") or ""
        else:
            technologies = project.technologies
            description = project.description or ""

        project_text += " " + " ".join(technologies)
        project_text += " " + description

    matched = []
    missing = []

    for skill in required_skills:

        if contains_skill(project_text, skill):
            matched.append(skill)
        else:
            missing.append(skill)

    return {
        "matched": matched,
        "missing": missing
    }


# ==========================================
# 6. EXPERIENCE
# ==========================================

def match_experience(required_years, candidate_years):

    if required_years is None or required_years <= 0:

        return {
            "status": "not_required",
            "required": required_years,
            "candidate": candidate_years
        }

    if candidate_years is None:

        return {
            "status": "unverified",
            "required": required_years,
            "candidate": None
        }

    if candidate_years >= required_years:
        status = "matched"
    else:
        status = "missing"

    return {
        "status": status,
        "required": required_years,
        "candidate": candidate_years
    }


# ==========================================
# 7. CERTIFICATIONS
# ==========================================

def match_certifications(
    required_certifications,
    candidate_certifications
):

    candidate_certs = {
        normalize_skill(cert)
        for cert in candidate_certifications
    }

    matched = []
    missing = []

    for certification in required_certifications:

        if normalize_skill(certification) in candidate_certs:
            matched.append(certification)
        else:
            missing.append(certification)

    return {
        "matched": matched,
        "missing": missing
    }


# ==========================================
# 8. EVALUATE CANDIDATE
# ==========================================

def evaluate_candidate(job_requirements, resume_data):

    required_skill_result = match_required_skill_evidence(
        job_requirements.required_skills,
        resume_data.technical_skills,
        resume_data.projects
    )

    preferred_skill_result = match_preferred_skills(
        job_requirements.preferred_skills,
        resume_data.technical_skills
    )

    education_result = match_education(
        job_requirements.required_education,
        resume_data.education
    )

    project_result = match_project_skills(
        job_requirements.required_skills,
        resume_data.projects
    )

    experience_result = match_experience(
        job_requirements.min_experience_years,
        resume_data.experience_years
    )

    certification_result = match_certifications(
        job_requirements.required_certifications,
        resume_data.certifications
    )

    return {
        "required_skills": required_skill_result,
        "preferred_skills": preferred_skill_result,
        "education": education_result,
        "project_skills": project_result,
        "experience": experience_result,
        "certifications": certification_result
    }


# ==========================================
# 9. CATEGORY SCORE
# ==========================================

def calculate_category_score(matched, total, weight):

    if total == 0:
        return None

    percentage = (matched / total) * 100

    weighted_score = (percentage / 100) * weight

    return round(weighted_score, 2)


# ==========================================
# 10. OVERALL SCORE
# ==========================================

def calculate_overall_score(evaluation, job_requirements):

    scores = {}

    # Required skills: 60%
    scores["required_skills"] = calculate_category_score(
        len(evaluation["required_skills"]["matched"]),
        len(job_requirements.required_skills),
        60
    )

    # Preferred skills: 10%
    scores["preferred_skills"] = calculate_category_score(
        len(evaluation["preferred_skills"]["matched"]),
        len(job_requirements.preferred_skills),
        10
    )

    # Education: 20%
    scores["education"] = calculate_category_score(
        len(evaluation["education"]["matched"]),
        len(job_requirements.required_education),
        20
    )

    # Experience: 5%
    experience = evaluation["experience"]

    if experience["status"] in ("not_required", "unverified"):
        scores["experience"] = None
    else:
        scores["experience"] = calculate_category_score(
            1 if experience["status"] == "matched" else 0,
            1,
            5
        )

    # Certifications: 5%
    scores["certifications"] = calculate_category_score(
        len(evaluation["certifications"]["matched"]),
        len(job_requirements.required_certifications),
        5
    )

    # Project skills are evidence for required skills.
    # They are not scored again to avoid double counting.

    applicable_scores = [
        score for score in scores.values()
        if score is not None
    ]

    weights = {
        "required_skills": 60,
        "preferred_skills": 10,
        "education": 20,
        "experience": 5,
        "certifications": 5
    }

    total_weight = sum(
        weights[category]
        for category, score in scores.items()
        if score is not None
    )

    if total_weight == 0:
        final_score = 0
    else:
        final_score = (
            sum(applicable_scores) / total_weight
        ) * 100

    return {
        "category_scores": scores,
        "total_weight": total_weight,
        "final_match_percentage": round(final_score, 2)
    }
