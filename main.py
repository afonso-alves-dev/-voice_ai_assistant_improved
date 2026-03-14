
from fastapi import FastAPI
from routes import auth, voice, dashboard

app = FastAPI(title="Voice AI Assistant")

app.include_router(auth.router)
app.include_router(voice.router)
app.include_router(dashboard.router)
