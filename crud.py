from app import models
from sqlalchemy.orm import Session

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user):
    new_user = models.User(username=user.username, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def create_profile(db: Session, user_id: int, profile):
    new_profile = models.UserProfile(
        user_id=user_id,
        weight=profile.weight,
        height=profile.height,
        age=profile.age,
        gender=profile.gender,
        activity_level=profile.activity_level
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

def get_profile_by_user_id(db: Session, user_id: int):
    return db.query(models.UserProfile).filter(models.UserProfile.user_id == user_id).first()




# from sqlalchemy.orm import Session
# from app import models, schemas

# def get_user_by_email(db: Session, email: str):
#     return db.query(models.User).filter(models.User.email == email).first()

# def create_user(db: Session, user: schemas.UserCreate):
#     db_user = models.User(username=user.username, email=user.email)
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     return db_user

# def get_user(db: Session, user_id: int):
#     return db.query(models.User).filter(models.User.id == user_id).first()

# def create_profile(db: Session, user_id: int, profile: schemas.UserProfile):
#     new_profile = models.UserProfile(
#         user_id=user_id,
#         weight=profile.weight,
#         height=profile.height,
#         age=profile.age,
#         gender=profile.gender,
#         activity_level=profile.activity_level,
#     )
#     db.add(new_profile)
#     db.commit()
#     db.refresh(new_profile)
#     return new_profile

# def get_profile_by_user_id(db: Session, user_id: int):
#     return db.query(models.UserProfile).filter(models.UserProfile.user_id == user_id).first()
