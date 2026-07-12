from sqlalchemy import Column, Integer, String
from database import Base


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    country_name = Column(String(50), nullable=False)
    coach_name = Column(String(50), nullable=False)
    group_name = Column(String(50), nullable=False)
    points = Column(Integer, nullable=False, default=0)
