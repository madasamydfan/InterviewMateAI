# from fastapi import FastAPI, UploadFile, File
# import os
# import shutil
# from resume_parser import parse_resume
# from ai_analyzer import analyze_resume
# from question_generator import generate_questions

# app = FastAPI()

# @app.post("/upload_resume/")
# async def upload_resume(file: UploadFile = File(...)):
#     # Save the uploaded file
#     file_path = f"uploads/{file.filename}"
#     os.makedirs(os.path.dirname(file_path), exist_ok=True)
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     # Parse the resume
#     resume_text = parse_resume(file_path)

#     # Analyze the resume using AI
#     analysis = analyze_resume(resume_text)

#     # Generate interview questions
#     questions = generate_questions(resume_text)

#     return {
#         "filename": file.filename,
#         "analysis": analysis,
#         "interview_questions": questions
#     }

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router  # Import all routes from routes.py

app = FastAPI(
    title="AI Interview Assistant",
    version="1.0.0",
    description="A voice-interactive AI system for resume-based interviews."
)

# Allow frontend connection (adjust in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # replace with frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)

@app.get("/")
async def root():
    return {"message": "AI Interview Backend Running 🚀"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
