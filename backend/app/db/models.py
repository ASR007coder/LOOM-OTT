# mini_OTT/backend/app/db/models.py
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    middle_name = Column(String, nullable=True)
    last_name = Column(String)
    phone = Column(String, unique=True, index=True)
    country = Column(String)
    state = Column(String)
    age = Column(Integer)
    hashed_password = Column(String)

    # RELATIONSHIP: This allows us to access user.subscription easily
    # uselist=False makes it a One-to-One relationship
    subscription = relationship("Subscription", back_populates="owner", uselist=False)

class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    # FOREIGN KEY: Links this row to a specific User ID
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    
    plan_name = Column(String, default="Premium")
    is_active = Column(Boolean, default=False)
    
    # Order tracking (for the 'Payment Intent' step)
    order_id = Column(String, nullable=True) 
    
    # Timing logic
    start_date = Column(DateTime, default=datetime.datetime.utcnow)
    end_date = Column(DateTime, nullable=True)

    # Link back to User
    owner = relationship("User", back_populates="subscription")

class Movie(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    genre = Column(String)
    description = Column(String)
    thumbnail = Column(String)
    youtube_id = Column(String)
    is_premium = Column(Boolean, default=True)