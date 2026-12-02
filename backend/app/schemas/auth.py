from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3)
    password: str = Field(..., min_length=4)

class RegistrationRequest(BaseModel):
    username: str = Field(..., min_length=3)
    password: str = Field(..., min_length=4)