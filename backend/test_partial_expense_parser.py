from app.services.expense_parser import (
    extract_partial_expense_details
)

questions = [
    "300 रुपये",
    "सब्जी",
    "दवाई",
    "1500 बिजली का बिल",
    "कुछ सामान"
]

for question in questions:

    result = extract_partial_expense_details(question)

    print("Question:", question)
    print("Result:", result)
    print("-" * 50)