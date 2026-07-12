from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Team
from schemas import TeamCreate, TeamResponse
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "World Cup API is running"}

@app.get("/teams", response_model=list[TeamResponse])
def get_teams(db: Session = Depends(get_db)):
    return crud.get_all_teams(db)

@app.get("/teams/{team_id}", response_model=TeamResponse)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = crud.get_team(db, team_id)

    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")

    return team

@app.post("/teams", response_model=TeamResponse)
def create_team(team: TeamCreate, db: Session = Depends(get_db)):
    return crud.create_team(db, team)

@app.put("/teams/{team_id}", response_model=TeamResponse)
def update_team(team_id: int, team: TeamCreate, db: Session = Depends(get_db)):
    update = crud.update_team(db, team_id, team)

    if update is None:
        raise HTTPException(status_code=404, detail="Team not found")

    return update

@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    delete = crud.delete_team(db, team_id)

    if delete is None:
        raise HTTPException(status_code=404, detail="Team not found")

    return {"message": "Delete successfully"}

@app.get("/teams/search", response_model=list[TeamResponse])
def search_team(group_name: str, db: Session = Depends(get_db)):
    return crud.search_team(db, group_name)

@app.get("/teams/sort", response_model=list[TeamResponse])
def sort_team(order: str = "desc", db: Session = Depends(get_db)):
    return crud.sort_team(db, order)