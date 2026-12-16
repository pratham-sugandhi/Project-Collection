from pydantic import BaseModel
from typing import List


class JobDescription(BaseModel):
    jobTitle : str | None
    company : str | None
    location : str | None
    salary : str | None
    requirements : list[str]
    skills : list[str]
    eligibility : str | None
    jobType : str | None
    experience_required: int | None = None


job_schema = JobDescription.model_json_schema()

response_format = {
    "type" : "json_object"
}


