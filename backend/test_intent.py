from app.services.intent_service import detect_intent


test_questions = [
    "आज मैंने सब्ज़ी पर 300 रुपये खर्च किए",
    "मुझे बैंक में खाता खोलना है",
    "महिलाओं के लिए सरकारी योजना बताओ",
    "मुझे कल दवाई याद दिलाना",
    "नमस्ते, आप कैसे हैं?"
]


for question in test_questions:

    intent = detect_intent(question)

    print(f"Question: {question}")
    print(f"Intent: {intent}")
    print("-" * 50)