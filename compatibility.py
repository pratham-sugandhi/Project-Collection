
def skill_matching(resume_skills, job_skills):

    resume_skills = {
        skill.lower().strip() for skill in resume_skills
    }

    job_skills = {
        skill.lower().strip() for skill in job_skills
    }

    matched_skills = resume_skills.intersection(job_skills)
    missing_skills = job_skills - resume_skills

    if not job_skills:
        return {
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0
        }

    match_percentage = (
        len(matched_skills) / len(job_skills)
    ) * 100

    return {
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills),
        "match_percentage": round(match_percentage, 2)
    }


def calculate_compatibility(scores):

    weights = {
        "skills": 35,
        "experience": 25,
        "requirements": 20,
        "education": 10,
        "keywords": 10
    }

    available_categories = [
        category for category in weights
        if scores.get(category) is not None
    ]

    if not available_categories:
        return None

    total_weight = sum(
        weights[category] for category in available_categories
    )

    final_score = sum(
        scores[category] * weights[category]
        for category in available_categories
    ) / total_weight

    return round(final_score, 2)

def experience_matching(resume_experience, required_experience):

    if required_experience is None:
        return {
            "candidate_experience": None,
            "required_experience": None,
            "match_percentage": None,
            "status": "Not specified"
        }

    if not resume_experience:
        return {
            "candidate_experience": None,
            "required_experience": required_experience,
            "match_percentage": None,
            "status": "Insufficient information"
        }

    candidate_experience = sum(
        exp.years_of_experience or 0
        for exp in resume_experience
    )

    if required_experience == 0:
        match_percentage = 100
    else:
        match_percentage = min(
            (candidate_experience / required_experience) * 100,
            100
        )

    return {
        "candidate_experience": candidate_experience,
        "required_experience": required_experience,
        "match_percentage": round(match_percentage, 2),
        "status": (
            "Meets requirement"
            if candidate_experience >= required_experience
            else "Below requirement"
        )
    }