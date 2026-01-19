from app.db.sqlite import SessionLocal, engine
from app.db.models import Movie, Base

# Ensure table exists
Base.metadata.create_all(bind=engine)

# backend/seed_movies.py

def seed():
    db = SessionLocal()
    db.query(Movie).delete() # Clear old .jpg data

    movies = [
        # SOUTH INDIAN (t1-t4)
        Movie(title="A..Aa", genre="South Indian Hits", thumbnail="t1.jpeg", 
              youtube_id="R7aCOI4DuA0", is_premium=False),
        Movie(title="ExtraOrdinary Man", genre="South Indian Hits", thumbnail="t2.jpeg", 
              youtube_id="M_NidvAtf6U", is_premium=True),
        Movie(title="Intelligent", genre="South Indian Hits", thumbnail="t3.jpeg", 
              youtube_id="m40O7I_8I0A", is_premium=True),
        Movie(title="Tholi Prema", genre="South Indian Hits", thumbnail="t4.jpeg", 
              youtube_id="y882ZvjGshE", is_premium=True),
        
        # BENGALI (t5-t8)
        Movie(title="Bindaas", genre="Bengali Blockbusters", thumbnail="t5.jpeg", 
              youtube_id="5I3-FvS8fXU", is_premium=True),
        Movie(title="Sathi", genre="Bengali Blockbusters", thumbnail="t6.jpeg", 
              youtube_id="CDjR6Ou8QJY", is_premium=False),
        Movie(title="Love Express", genre="Bengali Blockbusters", thumbnail="t7.jpeg", 
              youtube_id="eXF9K6XQ5gM", is_premium=True),
        Movie(title="Abhiman", genre="Bengali Blockbusters", thumbnail="t8.jpeg", 
              youtube_id="6R7L7uHq0-A", is_premium=True),
    ]

    db.add_all(movies)
    db.commit()
    db.close()
    print("✅ 8 Movies Seeded with .jpeg extensions!")

if __name__ == "__main__":
    seed()