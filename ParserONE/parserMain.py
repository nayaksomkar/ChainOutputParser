from pydantic import BaseModel, Field


class Resume(BaseModel):
    """Schema for structured resume data extracted from raw text."""

    name: str = Field(description="Full name of the candidate")
    email: str = Field(description="Candidate email address")
    phone: str = Field(description="Candidate phone number")
    skills: list[str] = Field(description="Technical and professional skills")
    experience: list[str] = Field(description="Work experience summaries")
    projects: list[str] = Field(description="Project titles and summaries")
    education: list[str] = Field(description="Educational qualifications")
    certifications: list[str] = Field(description="Certifications and courses")
    summary: str = Field(description="Professional summary of the candidate")
