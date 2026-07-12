from pydantic import BaseModel

class TeamCreate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int

class TeamResponse(BaseModel):
    id: int
    country_name: str
    coach_name: str
    group_name: str
    points: int

    class Config:
        from_attributes = True