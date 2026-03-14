
from fastapi import APIRouter,UploadFile,File,Depends
from config import client
from models import Conversation
from database import SessionLocal
from routes.auth import get_current_user
from gtts import gTTS
import shutil

router = APIRouter()

@router.post("/voice")
async def voice(file:UploadFile=File(...),user=Depends(get_current_user)):

    db=SessionLocal()

    temp_file=f"temp_{file.filename}"

    with open(temp_file,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

    with open(temp_file,"rb") as audio:

        transcript=client.audio.transcriptions.create(
            model="whisper-1",
            file=audio
        )

    text=transcript.text

    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"Você é um assistente inteligente"},
            {"role":"user","content":text}
        ]
    )

    answer=response.choices[0].message.content

    audio_file=f"response_{user.id}.mp3"

    tts=gTTS(text=answer,lang="pt")
    tts.save(audio_file)

    conv=Conversation(
        transcription=text,
        response=answer,
        audio_file=audio_file,
        user_id=user.id
    )

    db.add(conv)
    db.commit()

    return {"text":text,"response":answer,"audio":audio_file}
