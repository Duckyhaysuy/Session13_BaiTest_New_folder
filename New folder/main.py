from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db, engine, Base
import schemas
import services


Base.metadata.create_all(bind=engine)

app = FastAPI(title="World Cup Teams API")


# API 1: Kiểm tra server
@app.get("/")
def check_api():
    return {
        "message": "API đang chạy!"
    }


# API 2: Lấy danh sách đội tuyển
@app.get("/teams", response_model=List[schemas.Team])
def get_teams(db: Session = Depends(get_db)):
    return services.get_teams(db)


# API 3: Lấy chi tiết đội tuyển
@app.get("/teams/{team_id}", response_model=schemas.Team)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = services.get_team_by_id(db, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return team


# API 4: Thêm đội tuyển mới
@app.post("/teams", response_model=schemas.Team)
def create_team(team: schemas.TeamCreate, db: Session = Depends(get_db)):
    return services.create_team(db, team)


# API 5: Cập nhật đội tuyển
@app.put("/teams/{team_id}", response_model=schemas.Team)
def update_team(team_id: int, team: schemas.TeamUpdate, db: Session = Depends(get_db)):
    updated_team = services.update_team(db, team_id, team)
    if not updated_team:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return updated_team


# API 6: Xóa đội tuyển
@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    deleted_team = services.delete_team(db, team_id)
    if not deleted_team:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return {"message": f"Đã xóa đội tuyển có id = {team_id} thành công"}


# API 7: Tìm kiếm đội tuyển theo bảng đấu
@app.get("/teams/search", response_model=List[schemas.Team])
def search_teams(keyword: str, db: Session = Depends(get_db)):
    return services.search_teams_by_group(db, keyword)


# API 8: Sắp xếp đội tuyển theo điểm số
@app.get("/teams/sort", response_model=List[schemas.Team])
def sort_teams(order: Optional[str] = "desc", db: Session = Depends(get_db)):
    return services.sort_teams_by_points(db, order)
