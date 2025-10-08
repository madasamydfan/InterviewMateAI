from fastapi import APIRouter, UploadFile, File, Form
from modules.stt_service import convert_audio_to_text
from modules.tts_service import convert_text_to_audio
from processing.resume_parser import parse_resume
from processing.ai_analyzer import analyze_resume
from processing.question_generator import generate_questions
from core.interview_flow import conduct_interview
from fastapi.responses import JSONResponse
# from pydub import AudioSegment
# import os

router = APIRouter()
# Ensure temp folder exists
# os.makedirs("storage/temp_audio", exist_ok=True)
# -------- Resume Endpoints --------
@router.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    file_location = f"data/uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())

    resume_text = parse_resume(file_location)
    analysis = analyze_resume(resume_text)
    questions = generate_questions(resume_text)

    return {
        "filename": file.filename,
        "analysis": analysis,
        "questions": questions
    }

# -------- Mock Interview --------
# @router.post("/interview/start")
@router.post("/interview/start")
# async def interview_start(file: UploadFile = File(...)):
#     try:
#         # 1️⃣ Save uploaded WebM
#         webm_path = f"storage/temp_audio/{file.filename}"
#         with open(webm_path, "wb") as f:
#             f.write(await file.read())
#         print("🎧 WebM audio received:", webm_path)

#         # 2️⃣ Convert WebM → WAV (mono, 16kHz)
#         wav_path = webm_path.replace(".webm", ".wav")
#         audio = AudioSegment.from_file(webm_path, format="webm")
#         audio = audio.set_channels(1).set_frame_rate(16000)
#         audio.export(wav_path, format="wav")
#         print("🎧 Converted WAV path:", wav_path)

#         # 3️⃣ Read WAV bytes for STT
#         with open(wav_path, "rb") as f:
#             audio_bytes = f.read()

#         # 4️⃣ Convert audio → text
#         user_text = await convert_audio_to_text(audio_bytes)
#         print("🗣️ User said:", user_text)

#         # 5️⃣ Example AI response via TTS
#         ai_text = "Thank you for your response. Let's move to the next question."
#         tts_path = await convert_text_to_audio(ai_text)

#         return JSONResponse({
#             "user_text": user_text,
#             "ai_text": ai_text,
#             "tts_audio_url": f"http://127.0.0.1:8000/{tts_path}"
#         })

#     except Exception as e:
#         print("❌ Error in /interview/start:", e)
#         return JSONResponse({"error": str(e)})
async def start_interview(resume_data: dict):
    questions = resume_data.get("questions", [])
    feedback = await conduct_interview(questions, resume_data)
    return {"status": "completed", "feedback_summary": feedback}
# async def interview_start(file: UploadFile = File(...)):
    # Save uploaded audio
    audio_path = f"storage/temp_audio/{file.filename}"
    with open(audio_path, "wb") as f:
        f.write(await file.read())

    print("🎧 Audio received:", audio_path)

    # Convert to text (STT)
    user_text = await convert_audio_to_text(audio_path)
    print("🗣️ User said:", user_text)

    # Example TTS response
    ai_text = "Thank you for your response. Let's move to the next question."
    tts_path = await convert_text_to_audio(ai_text)

    return JSONResponse({
        "user_text": user_text,
        "ai_text": ai_text,
        "tts_audio_url": f"http://127.0.0.1:8000/{tts_path}"
    })
# -------- Speech Endpoints --------
@router.post("/speech/stt")
async def stt(file: bytes = None):
    text = await convert_audio_to_text(file)
    return {"text": text}

@router.post("/speech/tts")
async def tts(text: str = Form(...)):
    audio_file = await convert_text_to_audio(text)
    return {"audio_url": audio_file}
