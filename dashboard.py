
from fastapi import APIRouter,Depends
from database import SessionLocal
from models import Conversation
from routes.auth import get_current_user

router = APIRouter()

@router.get("/dashboard")
def dashboard(user=Depends(get_current_user)):

    db=SessionLocal()

    data=db.query(Conversation).filter(
        Conversation.user_id==user.id
    ).all()

    return [
        {
            "id":c.id,
            "text":c.transcription,
            "response":c.response,
            "audio":c.audio_file
        }
        for c in data
    ]
