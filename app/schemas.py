from pydantic import BaseModel, Field, ConfigDict
from typing import Annotated

Number = int | float

class LoginRequest(BaseModel):
    username: Annotated[str, Field(min_length=1, max_length=50)]
    password: Annotated[str, Field(min_length=1, max_length=128)]

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MatrixRequest(BaseModel):
    matrix_a: list[list[Number]] = Field(min_length=1)
    matrix_b: list[list[Number]] = Field(min_length=1)

class MatrixResponse(BaseModel):
    result: list[list[float | int]]

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
