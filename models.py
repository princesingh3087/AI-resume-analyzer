from pydantic import BaseModel


class jobD(BaseModel):
    role: str
    required_skill: list[str]
    preferred_skill: list[str]
    minimum_experience: float | None
    educational_requirements: list[str]
    responsibilities: list[str]


class matchresult(BaseModel):
    score: float
    details: dict


class Experince(BaseModel):
    company: str | None = None
    role: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used: list[str] = []


class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    total_experince_year: float | None = None
    skills: list[str] = []
    experince: list[Experince] = []
    education: list[str] = []
    projects: list[str] = []
    certifications: list[str] = []