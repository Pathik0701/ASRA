# ---------------------------------------------------------
# INTENT RECOGNITION SERVICE
# ---------------------------------------------------------

def detect_intent(question: str):

    question = question.lower()


    # EXPENSE INTENT
    expense_keywords = [
        "खर्च",
        "खर्चा",
        "खरीदा",
        "खरीद",
        "रुपये दिए",
        "पैसे दिए",
        "expense",
        "spent"
    ]

    for keyword in expense_keywords:
        if keyword in question:
            return "expense"


    # BANKING INTENT
    banking_keywords = [
        "बैंक",
        "खाता",
        "एटीएम",
        "बचत",
        "जमा",
        "निकालना",
        "bank",
        "account"
    ]

    for keyword in banking_keywords:
        if keyword in question:
            return "banking"


    # GOVERNMENT SCHEME INTENT
    scheme_keywords = [
        "योजना",
        "सरकारी",
        "पेंशन",
        "उज्ज्वला",
        "आवास योजना",
        "राशन",
        "scheme"
    ]

    for keyword in scheme_keywords:
        if keyword in question:
            return "scheme"


    # REMINDER INTENT
    reminder_keywords = [
        "याद दिलाना",
        "याद रखना",
        "याद कराना",
        "रिमाइंडर",
        "reminder",
        "remind me"
    ]

    for keyword in reminder_keywords:
        if keyword in question:
            return "reminder"


    # GENERAL INTENT
    return "general"