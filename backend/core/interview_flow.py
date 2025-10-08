import time
from modules.tts_service import convert_text_to_audio
from modules.stt_service import convert_audio_to_text
from core.answer_evaluator import evaluate_answer
from core.followup_logic import generate_followup_question
from core.conversation_log import log_interaction, summarize_feedback


async def conduct_interview(questions, resume_data):
    """
    Conducts a mock interview using TTS, STT, and evaluation logic.
    """
    print("\n🎯 Starting AI Mock Interview...\n")
    feedback_log = []
   


    for idx, question in enumerate(questions[:5], start=1):
        print(f"\n❓ Question {idx}: {question}")
        await convert_text_to_audio(question)  # TTS output

        print("🎤 Waiting for your answer...\n")
        user_answer = await convert_audio_to_text(None)  # STT input

        if not user_answer or len(user_answer.strip()) == 0:
            print("⚠️ No clear audio detected, skipping...\n")
            continue

        print(f"🗣️ You said: {user_answer}\n")

        # Evaluate response
        feedback = evaluate_answer(question, user_answer, resume_data)
        feedback_log.append({
            "question": question,
            "answer": user_answer,
            "feedback": feedback
        })

        # Log each turn
        log_interaction(question, user_answer, feedback)

        # Generate follow-up if needed
        if feedback["followup_needed"]:
            followup = generate_followup_question(question, user_answer)
            print(f"🔁 Follow-up: {followup}")
            await convert_text_to_audio(followup)
            follow_answer = await convert_audio_to_text(None)
            print(f"🗣️ Follow-up Answer: {follow_answer}\n")

            follow_feedback = evaluate_answer(followup, follow_answer, resume_data)
            feedback_log.append({
                "question": followup,
                "answer": follow_answer,
                "feedback": follow_feedback
            })
            log_interaction(followup, follow_answer, follow_feedback)

        time.sleep(1.5)

    # Print summary
    print("\n✅ Interview completed!\n")
    summarize_feedback(feedback_log)
    return feedback_log
