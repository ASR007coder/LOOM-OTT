import os
from app.db.sqlite import engine, SessionLocal, DB_PATH
from app.db.models import Base, Movie

def init_db():
    # 1. Ensure the 'database' folder exists
    db_dir = os.path.dirname(os.path.abspath(DB_PATH))
    if not os.path.exists(db_dir):
        print(f"📁 Creating database directory at: {db_dir}")
        os.makedirs(db_dir)

    # 2. Create all tables (Users, Movies, Subscriptions)
    print("🚀 Creating tables in ott_platform.db...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # 3. Seed the movie library
    if db.query(Movie).count() == 0:
        print("🍿 Seeding movie library...")
        movies = [
            Movie(title="A..Aa", genre="South Indian Hits", thumbnail="t1.jpeg", youtube_id="R7aCOI4DuA0", is_premium=False),
            Movie(title="ExtraOrdinary Man", genre="South Indian Hits", thumbnail="t2.jpeg", youtube_id="M_NidvAtf6U", is_premium=True),
            Movie(title="Intelligent", genre="South Indian Hits", thumbnail="t3.jpeg", youtube_id="m40O7I_8I0A", is_premium=True),
            Movie(title="Tholi Prema", genre="South Indian Hits", thumbnail="t4.jpeg", youtube_id="y882ZvjGshE", is_premium=True),
            Movie(title="Bindaas", genre="Bengali Blockbusters", thumbnail="t5.jpeg", youtube_id="5I3-FvS8fXU", is_premium=True),
            Movie(title="Sathi", genre="Bengali Blockbusters", thumbnail="t6.jpeg", youtube_id="CDjR6Ou8QJY", is_premium=False),
            Movie(title="Love Express", genre="Bengali Blockbusters", thumbnail="t7.jpeg", youtube_id="eXF9K6XQ5gM", is_premium=True),
            Movie(title="Abhiman", genre="Bengali Blockbusters", thumbnail="t8.jpeg", youtube_id="6R7L7uHq0-A", is_premium=True),
        ]
        db.add_all(movies)
        db.commit()
        print("✅ Success: Database initialized and movies seeded!")
    else:
        print("ℹ️ Movies already exist, skipping seed.")
    
    db.close()

if __name__ == "__main__":
    init_db()