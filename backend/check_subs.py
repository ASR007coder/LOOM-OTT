# check_subs.py
from app.db.session import SessionLocal
from app.db.models import Subscription, User

db = SessionLocal()

print("\n--- CHECKING ACTIVE SUBSCRIBERS ---")
# This query joins the tables using the relationship you built
active_subs = db.query(Subscription).filter(Subscription.is_active == True).all()

if not active_subs:
    print("No active subscriptions found in the database.")
else:
    for s in active_subs:
        # Since you didn't store the name in the Sub table, 
        # we 'reach across' to the User table via s.owner
        name = f"{s.owner.first_name} {s.owner.last_name}" if s.owner else "Unknown User"
        print(f"Subscriber: {name} | Plan: {s.plan_name} | Expires: {s.end_date}")

db.close()