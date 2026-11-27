def generate_response(intent: str, language: str = "hi") -> str:

    # -------------------------------------------------
    # HINDI RESPONSES
    # -------------------------------------------------

    if language == "hi":

        if intent == "expense":
            return (
                "मैं आपके घरेलू खर्चों को व्यवस्थित करने में "
                "मदद कर सकती हूँ। आप खर्चों को भोजन, शिक्षा, "
                "बिजली, स्वास्थ्य और यात्रा जैसी श्रेणियों में "
                "बाँट सकते हैं।"
            )

        elif intent == "banking":
            return (
                "बैंक खाता खोलने के लिए अपने नजदीकी बैंक की "
                "शाखा में जाएँ और आवश्यक दस्तावेजों के बारे में "
                "जानकारी लें। अपना OTP, PIN या पासवर्ड किसी "
                "के साथ साझा न करें।"
            )

        elif intent == "scheme":
            return (
                "मैं आपको सरकारी योजनाओं की जानकारी सरल भाषा "
                "में समझने में मदद कर सकती हूँ। आप महिलाओं, "
                "शिक्षा, स्वास्थ्य, आवास, रोजगार और पेंशन से "
                "संबंधित योजनाओं के बारे में पूछ सकती हैं। "
                "पात्रता और आवेदन की जानकारी आधिकारिक स्रोत "
                "से सत्यापित करें।"
            )

        elif intent == "reminder":
            return (
                "मैं आपकी याद रखने वाली चीजों को व्यवस्थित "
                "करने में मदद कर सकती हूँ। अभी वास्तविक "
                "रिमाइंडर सेट करने की सुविधा विकसित की जा रही है।"
            )

        else:
            return (
                "नमस्ते! मैं ASRA हूँ। मैं घरेलू खर्चों, "
                "बैंकिंग, सरकारी योजनाओं और रोजमर्रा के "
                "कामों में आपकी मदद कर सकती हूँ।"
            )

    # -------------------------------------------------
    # ENGLISH RESPONSES
    # -------------------------------------------------

    else:

        if intent == "expense":
            return (
                "I can help you organize household expenses. "
                "You can categorize spending into food, "
                "education, bills, healthcare, travel and savings."
            )

        elif intent == "banking":
            return (
                "For opening a bank account, visit your bank's "
                "official branch and ask about the required "
                "documents. Never share your OTP, PIN or password."
            )

        elif intent == "scheme":
            return (
                "I can help explain government schemes related "
                "to women, education, healthcare, housing, "
                "employment and pensions. Please verify eligibility "
                "and application details through official sources."
            )

        elif intent == "reminder":
            return (
                "I can help you organize things you need to "
                "remember. Actual reminder scheduling is "
                "still being developed."
            )

        else:
            return (
                "Hello! I am ASRA. I can help you with household "
                "expenses, banking guidance, government schemes "
                "and daily tasks."
            )