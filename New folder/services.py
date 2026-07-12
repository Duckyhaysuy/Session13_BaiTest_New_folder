from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
import models
import schemas


# 1. Lấy toàn bộ danh sách đội tuyển
def get_teams(db: Session):
    return db.query(models.Team).all()


# 2. Lấy chi tiết 1 đội tuyển theo id
def get_team_by_id(db: Session, team_id: int):
    return db.query(models.Team).filter(models.Team.id == team_id).first()


# 3. Thêm đội tuyển mới
def create_team(db: Session, team: schemas.TeamCreate):
    new_team = models.Team(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name,
        points=team.points,
    )
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team


# 4. Cập nhật đội tuyển theo id
def update_team(db: Session, team_id: int, team_data: schemas.TeamUpdate):
    team = get_team_by_id(db, team_id)
    if not team:
        return None

    team.country_name = team_data.country_name
    team.coach_name = team_data.coach_name
    team.group_name = team_data.group_name
    team.points = team_data.points

    db.commit()
    db.refresh(team)
    return team


# 5. Xóa đội tuyển theo id
def delete_team(db: Session, team_id: int):
    team = get_team_by_id(db, team_id)
    if not team:
        return None

    db.delete(team)
    db.commit()
    return team


# 6. Tìm kiếm đội tuyển theo bảng đấu (gần đúng, không phân biệt hoa/thường)
def search_teams_by_group(db: Session, keyword: str):
    return db.query(models.Team).filter(
        models.Team.group_name.ilike(f"%{keyword}%")
    ).all()


# 7. Sắp xếp đội tuyển theo điểm số (asc / desc)
def sort_teams_by_points(db: Session, order: str = "desc"):
    if order == "asc":
        return db.query(models.Team).order_by(asc(models.Team.points)).all()
    return db.query(models.Team).order_by(desc(models.Team.points)).all()
