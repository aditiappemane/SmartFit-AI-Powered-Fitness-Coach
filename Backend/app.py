# GET/POST/PUT/DELETE /workouts - Workout management
# GET/POST/PUT/DELETE /exercises - Exercise database
# GET/POST/PUT/DELETE /nutrition - Nutrition logging
# GET/POST/PUT/DELETE /progress - Progress tracking
# Users: id, username, email, password, age, weight, height, goals
# Workouts: id, user_id, plan_name, date, exercises, duration
# Nutrition: id, user_id, date, meals, calories, macros
# Progress: id, user_id, workout_id, sets, reps, weights, notes


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sessionmaker import Session
from sqlalchemy import create_engine,column,Integer,String
from sqlalchemy.orm import declarative_base, sessionmaker

# Database setup
Database_URl=" "
engine= create_engine(Database_URl, create_engine_args={"echo":True})
Base= declarative_base()
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)

# FastAPI app setup
app = FastAPI()

# Models
class Workout(Base):
    _tablename__ = 'workouts'
    id=column(Integer, primary_key=True, index=True)
    user_id = column(Integer, index=True)
    plan_name = column(String, index=True)
    date = column(String, index=True)
    exercises = column(String, index=True)
    duration = column(Integer, index=True)

class Exercise(Base):
    __tablename__ = 'exercises'
    id = column(Integer, primary_key=True, index=True)
    name = column(String, index=True)
    description = column(String, index=True)
    category = column(String, index=True)

class Nutrition(Base):
    __tablename__ = 'nutrition'
    id = column(Integer, primary_key=True, index=True)
    user_id = column(Integer, index=True)
    date = column(String, index=True)
    meals = column(String, index=True)
    calories = column(Integer, index=True)
    macros = column(String, index=True)

    class Progress(Base):
        __tablename__ = 'progress'
    id=column(Integer, primary_key=True, index=True)
    user_id = column(Integer, index=True)
    workout_id=column(Integer, index=True)
    sets=column(Integer, index=True)
    reps=column(Integer, index=True)
    weights=column(Integer, index=True)
    notes=column(Integer, index=True)
    
    #schema

    class workout(BaseModel):
        plan_name:str
        date:int
        Exercise:str
        durarion:int


    class Nutrition(BaseModel):
        meals:str
        calories:str
        macros:str

    class Progress(BaseModel):
        Workout_id=int
        sets=int
        reps=int
        weight:int
        notes:str

@app.get("/workout")
def worklist(id:int,db:session):
    db.query.all()

@app.get("/Nutirients")
def worklist(id:int,db:session):
    db.query.all()

@app.get("/progress")
def worklist(id:int,db:session):
    db.query.all()

@app.get("/workout/{user_id}")
def worklists(user_id:int,db:session):
    for user_id in Workout:
        if(user_id==workout.id):
            return user_id
    else:
        raise HTTPException("404 not found")
    
@app.get("/nutrients/{user_id}")
def worklists(user_id:int,db:session):
    for user_id in Workout:
        if(user_id==nutrients.id):
            return user_id
    else:
        raise HTTPException("404 not found")
    
@app.get("/progress/{user_id}")
def worklists(user_id:int,db:session):
    for user_id in progress:
        if(user_id==progress.id):
            return user_id
    else:
        raise HTTPException("404 not found")
    
@app.delete("/progress/{user_id}")
def worklists(user_id:int,db:session):
    for user_id in Progres:
        if(user_id==Progres.id):
             db.delete(user_id)
    else:
        raise HTTPException("404 not found")


 







    




