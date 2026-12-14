from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    service: str
    env: str
    registration_mode: str
