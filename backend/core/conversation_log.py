import os
import json
from datetime import datetime

LOG_DIR = "storage/conversation_logs"
os.makedirs(LOG_DIR, exist_ok=True)


def log_interaction(question, answer, feedback):
    """
    Save each interview interaction (question, answer, feedback) to a JSON file.
    Automatically creates a new file per session.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(LOG_DIR, f"session_{timestamp}.json")

    entry = {
        "timestamp": timestamp,
        "question": question,
        "answer": answer,
        "feedback": feedback,
    }

    # Append to existing file or create new
    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append(entry)

    with open(log_file, "w") as f:
        json.dump(data, f, indent=4)

    print(f"📝 Logged interaction -> {log_file}")


def summarize_feedback(feedback_log):
    """
    Summarize feedback metrics and print interview performance.
    """
    if not feedback_log:
        print("⚠️ No responses recorded. Skipping feedback summary.")
        return

    valid_entries = [f for f in feedback_log if "feedback" in f and f["feedback"]]

    if not valid_entries:
        print("⚠️ No valid feedback entries found.")
        return

    try:
        avg_rel = sum(f["feedback"]["relevance_score"] for f in valid_entries) / len(valid_entries)
        avg_conf = sum(f["feedback"]["confidence_score"] for f in valid_entries) / len(valid_entries)
    except ZeroDivisionError:
        print("⚠️ Could not compute averages due to empty values.")
        return

    print("\n🧾 FEEDBACK SUMMARY:")
    print("============================================================")
    print(f"Average Relevance Score: {avg_rel:.2f}/10")
    print(f"Average Confidence Score: {avg_conf:.2f}/10")

    if avg_conf > 7:
        print("✅ Great confidence and clarity. You’re interview-ready!")
    elif avg_conf > 4:
        print("⚙️ Good effort. Try improving fluency and structure.")
    else:
        print("💡 Work on confidence and technical clarity for next time.")
