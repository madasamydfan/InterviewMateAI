def generate_followup_question(previous_question, user_answer):
    if "project" in previous_question.lower():
        return "Can you explain the specific role you played in that project?"
    elif "yourself" in previous_question.lower():
        return "Could you share more about your strengths or technical areas of interest?"
    elif len(user_answer.split()) < 8:
        return "Could you describe your answer a bit more in detail?"
    else:
        return "Can you provide a specific example to support your answer?"
