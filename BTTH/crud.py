from sqlalchemy.orm import Session
from sqlalchemy import desc
from models import Team

def get_all_teams(db: Session):
    return db.query(Team).all()

def get_team(db: Session, team_id: int):
    return db.query(Team).filter(Team.id == team_id).first()

def create_team(db: Session, team):
    new_team = Team(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name,
        points=team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team

def update_team(db: Session, team_id: int, team):
    old_team = db.query(Team).filter(Team.id == team_id).first()
    if old_team:
        old_team.country_name = team.country_name
        old_team.coach_name = team.coach_name
        old_team.group_name = team.group_name
        old_team.points = team.points
        db.commit()
        db.refresh(old_team)
    return old_team

def delete_team(db: Session, team_id: int):
    team = db.query(Team).filter(Team.id == team_id).first()
    if team:
        db.delete(team)
        db.commit()
    return team

def search_team(db: Session, keyword: str):
    return db.query(Team).filter(
        Team.group_name.like(f"%{keyword}%")
    ).all()

def sort_team(db: Session, order: str):
    if order == "asc":
        return db.query(Team).order_by(Team.points).all()
    return db.query(Team).order_by(desc(Team.points)).all()