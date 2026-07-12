from pydantic import BaseModel



class TeamCreate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int = 0


class TeamUpdate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int



class Team(BaseModel):
    id: int
    country_name: str
    coach_name: str
    group_name: str
    points: int

    class Config:
        from_attributes = True
