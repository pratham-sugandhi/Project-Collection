
from pydantic import BaseModel, Field


class Experience(BaseModel):
    jobTitle: str | None = None
    company: str | None = None
    duration: str | None = None
    years_of_experience: int | None = None
    projects: list[str] = Field(default_factory=list)


class ResumeDescription(BaseModel):

    name: str | None = None
    email: str | None = None
    phone: str | None = None
    skills: list[str] = Field(default_factory=list)
    experience: list[Experience] = Field(default_factory=list)
    education: str | None = None
    github: str | None = None
    linkedin: str | None = None
    keywords: list[str] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)


resume_schema = ResumeDescription.model_json_schema()

response_format = {
    "type": "json_object"
}
