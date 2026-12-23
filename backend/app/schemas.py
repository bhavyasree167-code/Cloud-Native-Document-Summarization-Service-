from pydantic import BaseModel, Field
from datetime import datetime


class SummaryCreate(BaseModel):
    filename: str = Field(min_length=1)
    summary: str = Field(min_length=1)
    key_points: str = Field(min_length=1)


class SummaryResponse(BaseModel):
    id: int
    filename: str
    summary: str
    key_points: str
    created_at: datetime