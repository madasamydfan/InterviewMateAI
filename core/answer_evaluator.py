import re

def evaluate_answer(question, answer, resume_data):
    answer_lower = answer.lower()

    # Pull keywords from resume text for basic relevance checking
    resume_text = resume_data.get("analysis", "").lower()
    keywords = [kw for kw in ["python", "react", "java", "project", "lead", "team", "hackerrank", "leetcode"] if kw in resume_text]

    # Simple metrics
    relevance = sum(kw in answer_lower for kw in keywords)
    length_score = min(len(answer.split()) / 30, 1.0) * 5  # up to 5 points
    clarity_penalty = len(re.findall(r"\b(um|uh|like|actually|maybe)\b", answer_lower)) * -0.5

    relevance_score = min(5, relevance + length_score + clarity_penalty)

    followup_needed = relevance_score < 2.5 or len(answer.split()) < 10

    feedback_text = "Good answer with clear relevance." if relevance_score >= 3 else "Needs improvement — elaborate more."
    if clarity_penalty < 0:
        feedback_text += " Avoid filler words."

    return {
        "relevance_score": round(relevance_score, 2),
        "clarity_score": round(max(0, 5 + clarity_penalty), 2),
        "confidence_score": 4.0 if len(answer) > 50 else 2.5,
        "followup_needed": followup_needed,
        "comments": feedback_text
    }
