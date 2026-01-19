# mini_OTT backend/auth/routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db.sqlite import get_db
from ..db.models import User
from . import schemas, utils
from app.db.models import Movie
import uuid
from datetime import datetime, timedelta
from app.db.models import Subscription
import app.auth.utils as utils
import jwt
import asyncio
# for mongo db
from ..db.mongo_config import events_collection, log_event


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
async def register(user_data: schemas.UserRegister, db: Session = Depends(get_db)):
    if user_data.password != user_data.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    
    existing = db.query(User).filter(User.phone == user_data.phone).first()
    if existing:
        raise HTTPException(status_code=400, detail="Phone already registered")
    
    hashed = utils.hash_password(user_data.password)
    new_user = User(
        first_name=user_data.first_name, middle_name=user_data.middle_name,
        last_name=user_data.last_name, phone=user_data.phone,
        country=user_data.country, state=user_data.state,
        age=user_data.age, hashed_password=hashed
    )
    db.add(new_user)
    db.commit()
    # for mongo db logging 
    # Ensure this import is correct
    await log_event(
        phone=user_data.phone, 
        event_type="registration", 
        details={"country": user_data.country, "age": user_data.age}
    )
    # ---------------------------

    return {"message": "User registered successfully"}


# --- LOGIN ROUTE WITH MONGODB LOGGING ---

@router.post("/login")
async def login(creds: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == creds.phone).first()
    if not user or not utils.verify_password(creds.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid phone or password")
    
    # --- LOG TO MONGODB ---
    await log_event(
        phone=user.phone, 
        event_type="login", 
        details={"first_name": user.first_name} # Minimal info for the log
    )
    
    token = utils.create_access_token(data={"sub": user.phone})
    return {"access_token": token, "token_type": "bearer"}



@router.get("/me")
def get_me(token: str, db: Session = Depends(get_db)):
    try:
        # 1. Decode the token using your secret key from utils
        from jose import jwt
        payload = jwt.decode(token, utils.SECRET_KEY, algorithms=[utils.ALGORITHM])
        phone: str = payload.get("sub")
        
        if phone is None:
            raise HTTPException(status_code=401, detail="Invalid token payload")
            
        # 2. Fetch user details from database using the phone number
        user = db.query(User).filter(User.phone == phone).first()
        
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
            
        return {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "phone": user.phone,
            "country": user.country
        }
    except Exception as e:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
@router.get("/movies")
def get_movies(db: Session = Depends(get_db)):
    return db.query(Movie).all()


# --- NEW PAYMENT ROUTES ---
@router.post("/payment/create") # <--- MUST BE ON ITS OWN LINE
def create_payment(token: str, plan_name: str, db: Session = Depends(get_db)):
    try:
        # Use jose jwt consistently
        from jose import jwt
        payload = jwt.decode(token, utils.SECRET_KEY, algorithms=[utils.ALGORITHM])
        phone = payload.get("sub")
        user = db.query(User).filter(User.phone == phone).first()

        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        new_order_id = f"PAY_{uuid.uuid4().hex[:8].upper()}"

        # Logic to ensure the subscription record is created/updated
        sub = db.query(Subscription).filter(Subscription.user_id == user.id).first()
        if not sub:
            sub = Subscription(user_id=user.id)
            db.add(sub)
        
        sub.plan_name = plan_name
        sub.order_id = new_order_id
        sub.is_active = False 
        
        db.commit()
        return {"order_id": new_order_id}
    except Exception as e:
        print(f"Error in create_payment: {e}")
        raise HTTPException(status_code=400, detail="Invalid token or request")

@router.post("/payment/confirm")
def confirm_payment(token: str, order_id: str, db: Session = Depends(get_db)):
    # 1. Find the subscription record by order_id
    sub = db.query(Subscription).filter(Subscription.order_id == order_id).first()

    if not sub:
        # If order_id isn't found, it's a 404, not a 401
        raise HTTPException(status_code=404, detail="Order ID not found in database")

    # 2. Safety Check for Plan Name
    current_plan = sub.plan_name if sub.plan_name else "Monthly"
    
    days_to_add = 30
    if "Quarterly" in current_plan: days_to_add = 90
    elif "Half-Yearly" in current_plan: days_to_add = 180
    elif "Yearly" in current_plan: days_to_add = 365

    # 3. Activation
    sub.is_active = True
    sub.start_date = datetime.utcnow()
    sub.end_date = datetime.utcnow() + timedelta(days=days_to_add)
    
    try:
        db.commit()
        db.refresh(sub)
        return {"status": "success", "message": f"Activated for {days_to_add} days"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database update failed")
    

@router.get("/status")
def check_status(token: str, db: Session = Depends(get_db)):
    from jose import jwt
    try:
        # 1. Decode token to find the user
        payload = jwt.decode(token, utils.SECRET_KEY, algorithms=[utils.ALGORITHM])
        phone = payload.get("sub")
        user = db.query(User).filter(User.phone == phone).first()

        if not user or not user.subscription:
            return {"is_active": False}

        # 2. Check if subscription is active AND not expired
        now = datetime.utcnow()
        if user.subscription.is_active and user.subscription.end_date > now:
            return {"is_active": True, "expires_on": user.subscription.end_date}
        
        return {"is_active": False}
    except:
        return {"is_active": False}



@router.get("/admin/stats")
async def get_admin_stats(db: Session = Depends(get_db)):
    # 1. SQLITE DATA (Users & Subs)
    total_users = db.query(User).count()
    paid_users = db.query(Subscription).filter(Subscription.is_active == True).count()
    unpaid_users = total_users - paid_users

    # 2. MONGODB DATA (Login Activity)
    # We count how many unique users logged in today
    pipeline = [
        {"$match": {"event_type": "login"}},
        {"$group": {"_id": "$phone"}}
    ]
    cursor = events_collection.aggregate(pipeline)
    login_users_list = await cursor.to_list(length=1000)
    login_count = len(login_users_list)

    return {
        "total": total_users,
        "paid": paid_users,
        "unpaid": unpaid_users,
        "active_logins": login_count
    }


# --- NEW ADMIN ROUTE FOR ACTIVE USERS LIST ---
@router.get("/admin/active-users-list")
async def get_active_users(db: Session = Depends(get_db)):
    from datetime import datetime, timedelta
    
    # 1. Get unique phone numbers from MongoDB that logged in recently (last 24h)
    time_threshold = datetime.utcnow() - timedelta(hours=24)
    active_phones = await events_collection.distinct(
        "phone", 
        {"event_type": "login", "timestamp": {"$gte": time_threshold}}
    )

    # 2. Match these phones with SQLite to get Country, State, and Payment Status
    active_user_details = []
    for phone in active_phones:
        user = db.query(User).filter(User.phone == phone).first()
        if user:
            # Check payment status
            is_paid = user.subscription.is_active if user.subscription else False
            
            active_user_details.append({
                "name": f"{user.first_name} {user.last_name}",
                "phone": user.phone,
                "country": user.country,
                "state": user.state,
                "status": "Premium" if is_paid else "Free"
            })

    return active_user_details









































