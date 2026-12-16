import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

# ---- 
from resumeLoader import get_all_resumes
from jobDescription import JobDescription, job_schema
from resumeDescriptor import ResumeDescription, resume_schema

resumes = get_all_resumes()
if not resumes:
    raise ValueError("No valid resumes found in the folder.")

response_format = {"type": "json_object"}


# extracting job description information in JSON format
system_job_message = {
    "role" : "system",
    "content" : f"""
    You are an information extraction assistant.

    Extract job description information from the user's message.

    Return a JSON object following this structure:
    {job_schema}

    Return only valid JSON.
    """
}

job_description = input("Enter Job Description: ")
user_job_message = {
    "role" : "user",
    "content" : job_description
}

response = client.chat.completions.create(
    model=model, temperature=0.2, messages=[system_job_message, user_job_message], response_format = response_format
)

job_json = response.choices[0].message.content
job_data = JobDescription.model_validate_json(job_json)


# extracting resume information in JSON format
resume_data_list = []

for resume in resumes:
    system_prompt = f"""
    You are an information extraction assistant.

    Extract resume information from the user's message.

    Return a JSON object following this structure:
    {resume_schema}

    Return only valid JSON.
    """

    system_message = {
        "role" : "system",
        "content" : system_prompt
    }

    user_message = {
        "role" : "user",
        "content" : resume
    }

    response = client.chat.completions.create(
        model=model, temperature=0.1, messages=[system_message, user_message], response_format = response_format
    )

    # extract json
    resume_json = response.choices[0].message.content
    resume_data = ResumeDescription.model_validate_json(resume_json)
    resume_data_list.append(resume_data)


print("RESUME DATA GENERATED")
# print(resume_data_list)

print("JOB DESCRIPTION DATA GENERATED")
# print(job_data.model_dump())

# COMPATIBILITY ANALYSIS
from compatibility import (
    skill_matching,
    experience_matching,
    calculate_compatibility
)

for resume in resume_data_list:

    skill_result = skill_matching(
        resume.skills,
        job_data.skills
    )

    experience_result = experience_matching(
        resume.experience,
        job_data.experience_required
    )

    scores = {
        "skills": skill_result["match_percentage"],
        "experience": experience_result["match_percentage"],
        "requirements": None,
        "education": None,
        "keywords": None
    }

    final_score = calculate_compatibility(scores)

    print("\n--- COMPATIBILITY REPORT ---")

    print("Candidate:", resume.name)
    print("Matched skills:", skill_result["matched_skills"])
    print("Missing skills:", skill_result["missing_skills"])
    print("Skill match:", skill_result["match_percentage"], "%")

    print("Experience Analysis:", experience_result)
    print("Final Compatibility Score:", final_score)