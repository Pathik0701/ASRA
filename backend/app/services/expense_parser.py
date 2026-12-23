import re

from decimal import Decimal

def extract_expense_details(question: str):

    text = question.lower().strip()

    # -------------------------------------------------
    # EXTRACT AMOUNT
    # -------------------------------------------------

    amount_match = re.search(
        r'\d+(?:,\d{3})*(?:\.\d{1,2})?',
        text
    )

    if not amount_match:
        return None

    amount = Decimal(
        amount_match.group().replace(",", "")
    )


    # -------------------------------------------------
    # DETECT CATEGORY
    # -------------------------------------------------

    if any(word in text for word in [
        "सब्जी", "दूध", "खाना", "राशन",
        "भोजन", "किराना", "food", "grocery"
    ]):
        category = "Food"
        title = "Food expense"

    elif any(word in text for word in [
        "बिजली", "पानी", "गैस", "बिल",
        "electricity", "bill"
    ]):
        category = "Bills"
        title = "Household bill"

    elif any(word in text for word in [
        "दवाई", "डॉक्टर", "अस्पताल",
        "medicine", "medical", "health"
    ]):
        category = "Healthcare"
        title = "Healthcare expense"

    elif any(word in text for word in [
        "स्कूल", "कॉलेज", "पढ़ाई",
        "किताब", "education", "school"
    ]):
        category = "Education"
        title = "Education expense"

    elif any(word in text for word in [
        "बस", "ऑटो", "ट्रेन", "पेट्रोल",
        "यात्रा", "travel", "transport"
    ]):
        category = "Transport"
        title = "Transport expense"

    else:
        category = "Other"
        title = "Household expense"


    # -------------------------------------------------
    # RETURN EXTRACTED DETAILS
    # -------------------------------------------------

    return {
        "amount": amount,
        "title": title,
        "category": category,
        "note": question
    }

def extract_partial_expense_details(question: str):

    text = question.lower().strip()

    # -------------------------------------------------
    # EXTRACT AMOUNT (OPTIONAL)
    # -------------------------------------------------

    amount_match = re.search(
        r'\d+(?:,\d{3})*(?:\.\d{1,2})?',
        text
    )

    amount = None

    if amount_match:
        amount = Decimal(
            amount_match.group().replace(",", "")
        )

    # -------------------------------------------------
    # DETECT CATEGORY (OPTIONAL)
    # -------------------------------------------------

    category = None
    title = None

    if any(word in text for word in [
        "सब्जी", "दूध", "खाना", "राशन",
        "भोजन", "किराना", "food", "grocery"
    ]):
        category = "Food"
        title = "Food expense"

    elif any(word in text for word in [
        "बिजली", "पानी", "गैस", "बिल",
        "electricity", "bill"
    ]):
        category = "Bills"
        title = "Household bill"

    elif any(word in text for word in [
        "दवाई", "डॉक्टर", "अस्पताल",
        "medicine", "medical", "health"
    ]):
        category = "Healthcare"
        title = "Healthcare expense"

    elif any(word in text for word in [
        "स्कूल", "कॉलेज", "पढ़ाई",
        "किताब", "education", "school"
    ]):
        category = "Education"
        title = "Education expense"

    elif any(word in text for word in [
        "बस", "ऑटो", "ट्रेन", "पेट्रोल",
        "यात्रा", "travel", "transport"
    ]):
        category = "Transport"
        title = "Transport expense"

    # -------------------------------------------------
    # RETURN PARTIAL DETAILS
    # -------------------------------------------------

    return {
        "amount": amount,
        "title": title,
        "category": category,
        "note": question
    }