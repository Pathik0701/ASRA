from app.services.expense_parser import extract_expense_details


test_questions = [
    "आज मैंने सब्ज़ी पर 300 रुपये खर्च किए",
    "मैंने दवाई के लिए 250 रुपये खर्च किए",
    "बिजली का बिल 1500 रुपये भरा",
    "बच्चों की किताबों पर 500 रुपये खर्च किए",
    "पेट्रोल पर 200 रुपये खर्च किए",
    "आज कुछ सामान खरीदा"
]


for question in test_questions:

    result = extract_expense_details(question)

    print(f"Question: {question}")
    print(f"Result: {result}")
    print("-" * 60)