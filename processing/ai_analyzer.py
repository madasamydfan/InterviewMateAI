from google import genai
import os

# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
client = genai.Client(api_key="AIzaSyCrZEIuyy6eNstYHjNe4hlyZDhN0uEXS9M")
def analyze_resume(resume_text: str) -> str:
    prompt = f"Analyze this resume and give a summary, highlighting strengths and weaknesses:\n\n{resume_text}"
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print(response.text)
    return response.text
