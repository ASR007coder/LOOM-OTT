# LOOM - OTT Platform Backend

A FastAPI-based backend for a streaming service using a hybrid database architecture.

## 🚀 Features
- **FastAPI**: High-performance asynchronous API.
- **SQLite**: Stores user identity, profiles, and payment status.
- **MongoDB Atlas**: Cloud-based event logging for user activity.
- **JWT Authentication**: Secure login and registration.

## 🛠️ Setup
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`.
3. Install dependencies: `pip install -r requirements.txt`.
4. Create a `.env` file based on `.env.example`.
5. Run the server: `uvicorn main:app --reload`.