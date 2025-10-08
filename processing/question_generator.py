from google import genai
import os

# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
client = genai.Client(api_key="AIzaSyCrZEIuyy6eNstYHjNe4hlyZDhN0uEXS9M")
def generate_questions(resume_text: str) -> list:
    prompt = f"Based on this resume, generate a list of interview questions:\n\n{resume_text}"
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    # Split by lines or numbers to get a list of questions
    questions = [q.strip() for q in response.text.split("\n") if q.strip()]
    print(questions)
    return questions
