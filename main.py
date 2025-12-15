from fastapi import FastAPI, Body, Depends
from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import Base, engine, SessionLocal
from app.utils import calculate_bmr, calculate_tdee, get_food_nutrition, evaluate_food




# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Healthy Food Detector API")


from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"] for strict mode
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Healthy Food Detector Backend is running successfully!"}


# ✅ STEP 1: Create or login a user (email + username)
@app.post("/user/create")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = crud.get_user_by_email(db, user.email)
    if existing_user:
        return {"message": "User already exists", "user_id": existing_user.id}
    new_user = crud.create_user(db, user)
    return {"message": "User created successfully", "user_id": new_user.id}


# ✅ STEP 2: Create a user profile (after login)
@app.post("/profile/{user_id}")
def create_profile(user_id: int, profile: schemas.UserProfile, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        return {"error": "User not found"}

    new_profile = crud.create_profile(db, user_id, profile)

    bmr = calculate_bmr(profile.weight, profile.height, profile.age, profile.gender)
    tdee = calculate_tdee(bmr, profile.activity_level)
    protein_target = profile.weight * 1.6

    return {
        "message": "Profile saved successfully!",
        "profile_id": new_profile.id,
        "BMR": round(bmr, 2),
        "TDEE": round(tdee, 2),
        "Protein_Target": round(protein_target, 2),
    }


# ✅ STEP 3: Analyze food for a specific user
@app.post("/food/{user_id}")
def analyze_food(
    user_id: int,
    food: schemas.FoodInput = Body(...),
    db: Session = Depends(get_db)
):
    user_profile = crud.get_profile_by_user_id(db, user_id)
    if not user_profile:
        return {"error": "Profile not found. Please create one first."}

    food_info = get_food_nutrition(food.name)
    if not food_info:
        return {"error": "Food not found in database"}

    # Adjust by portion
    for key in ["calories", "protein", "fat", "carbs", "sodium", "sugar"]:
        food_info[key] = round(food_info[key] * food.portion, 2)

    bmr = calculate_bmr(user_profile.weight, user_profile.height, user_profile.age, user_profile.gender)
    tdee = calculate_tdee(bmr, user_profile.activity_level)
    protein_target = user_profile.weight * 1.6

    evaluation = evaluate_food(food_info, tdee, protein_target)

    # Save log
    food_log = models.FoodLog(
        user_id=user_id,
        food_name=food.name,
        calories=food_info["calories"],
        protein=food_info["protein"],
        fat=food_info["fat"],
        carbs=food_info["carbs"],
        sodium=food_info["sodium"],
        sugar=food_info["sugar"],
        decision=evaluation["decision"],
        reason=evaluation["reason"]
    )
    db.add(food_log)
    db.commit()

    return {
        "food": food_info,
        "decision": evaluation["decision"],
        "reason": evaluation["reason"]
    }
    
    
@app.get("/food_logs")
def get_food_logs(db: Session = Depends(get_db)):
    logs = db.query(models.FoodLog).all()
    return logs

