
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)  # ✅ added length
    email = Column(String(255), unique=True, nullable=False)     # ✅ added length

    # Relationships
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    food_logs = relationship("FoodLog", back_populates="user")


class UserProfile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    weight = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)                  # ✅ added length
    activity_level = Column(String(30), nullable=False)          # ✅ added length

    # Relationship back to User
    user = relationship("User", back_populates="profile")


class FoodLog(Base):
    __tablename__ = "food_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    food_name = Column(String(100), nullable=False)              # ✅ added length
    calories = Column(Float)
    protein = Column(Float)
    fat = Column(Float)
    carbs = Column(Float)
    sodium = Column(Float)
    sugar = Column(Float)
    decision = Column(String(50))                                # ✅ added length
    reason = Column(String(255))                                 # ✅ added length

    # Relationship back to User
    user = relationship("User", back_populates="food_logs")



# from sqlalchemy import Column, Integer, String, Float, ForeignKey
# from sqlalchemy.orm import relationship
# from app.database import Base

# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String(100))
#     email = Column(String(150), unique=True)

#     profile = relationship("UserProfile", back_populates="user", uselist=False)
#     logs = relationship("FoodLog", back_populates="user")

# class UserProfile(Base):
#     __tablename__ = "user_profiles"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"))

#     weight = Column(Float)
#     height = Column(Float)
#     age = Column(Integer)
#     gender = Column(String(10))
#     activity_level = Column(String(20))

#     user = relationship("User", back_populates="profile")

# class FoodLog(Base):
#     __tablename__ = "food_logs"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"))

#     food_name = Column(String(100))
#     calories = Column(Float)
#     protein = Column(Float)
#     fat = Column(Float)
#     carbs = Column(Float)
#     sodium = Column(Float)
#     sugar = Column(Float)
#     decision = Column(String(20))
#     reason = Column(String(255))

#     user = relationship("User", back_populates="logs")

