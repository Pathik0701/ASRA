from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from sqlalchemy import func

from app.schemas.assistant import AssistantRequest, AssistantResponse

from app.services.intent_service import detect_intent
from app.services.assistant_service import generate_response
from app.services.expense_parser import extract_partial_expense_details
from app.services.expense_service import save_expense
from app.services.pending_expense_service import (
    get_pending_expense,
    update_pending_expense,
    clear_pending_expense
)

from app.database.connection import get_db
from app.dependencies import get_current_user
from app.models import User

router = APIRouter(prefix="/assistant", tags=["Assistant"])


@router.post("/ask", response_model=AssistantResponse)
def ask_assistant(
    request: AssistantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    question = request.question.strip()
    language = request.language

    # STEP 1: Check whether this user already has a pending expense.
    pending = get_pending_expense(db, current_user)


    # Expire pending expenses after 30 minutes of inactivity.
    if pending is not None:

        last_activity = pending.updated_at or pending.created_at

        # Get current time from PostgreSQL.
        db_now = db.query(func.localtimestamp()).scalar()

        if db_now - last_activity > timedelta(minutes=30):

            clear_pending_expense(db, current_user)

            pending = None

    
    # Check whether the user wants to cancel the pending expense.
    if pending is not None:

        cancel_keywords = [
            "रहने दो",
            "छोड़ दो",
            "छोड़ो",
            "रद्द करो",
            "रद्द कर दो",
            "कैंसल",
            "नहीं चाहिए",
            "cancel",
            "never mind"
        ]

        normalized_question = question.lower().strip()

        if any(keyword in normalized_question for keyword in cancel_keywords):

            clear_pending_expense(db, current_user)

            answer = (
                "ठीक है। आपका खर्च रद्द कर दिया गया है। "
                "कोई रिकॉर्ड सेव नहीं किया गया।"
                if language == "hi"
                else "Okay. Your expense has been cancelled. "
                     "No expense was saved."
            )

            return AssistantResponse(
                success=True,
                answer=answer,
                intent="expense",
                language=language,
                action_required=False
            )


    # STEP 2: Continue an existing expense conversation.
    if pending is not None:

        details = extract_partial_expense_details(question)

        has_new_detail = (
            details["amount"] is not None
            or details["category"] is not None
        )


        # Handle unrelated questions without losing pending expense.
        if not has_new_detail:

            new_intent = detect_intent(question)

            if new_intent != "expense" and new_intent != "general":

                answer = generate_response(
                    intent=new_intent,
                    language=language
                )

                return AssistantResponse(
                    success=True,
                    answer=answer,
                    intent=new_intent,
                    language=language,
                    action_required=False
                )


        if has_new_detail:

            update_pending_expense(
                db=db,
                current_user=current_user,
                expense_details=details,
                language=language
            )

            pending = get_pending_expense(db, current_user)

        # Ask for whichever required detail is still missing.
        if pending.amount is None:

            answer = (
                "कृपया बताएं कि कितने रुपये खर्च हुए?"
                if language == "hi"
                else "Please tell me how much you spent."
            )

            return AssistantResponse(
                success=True,
                answer=answer,
                intent="expense",
                language=language,
                action_required=False
            )

        if pending.category is None:

            answer = (
                "आपने कितने रुपये खर्च किए, यह समझ गया। "
                "अब बताएं कि पैसे किस चीज़ पर खर्च हुए?"
                if language == "hi"
                else "I have the amount. What did you spend the money on?"
            )

            return AssistantResponse(
                success=True,
                answer=answer,
                intent="expense",
                language=language,
                action_required=False
            )

        # STEP 3: Both amount and category are available.
        expense_details = {
            "amount": pending.amount,
            "title": pending.title or "Household expense",
            "category": pending.category,
            "note": pending.note or question
        }

        expense = save_expense(
            db=db,
            current_user=current_user,
            expense_details=expense_details
        )

        clear_pending_expense(db, current_user)

        answer = (
            f"आपका {expense.amount} रुपये का "
            f"{expense.category} खर्च सफलतापूर्वक दर्ज कर दिया गया है।"
            if language == "hi"
            else f"Your expense of ₹{expense.amount} for "
                 f"{expense.category} has been recorded successfully."
        )

        return AssistantResponse(
            success=True,
            answer=answer,
            intent="expense",
            language=language,
            action_required=True
        )

    # STEP 4: No pending expense. Detect a new intent.
    intent = detect_intent(question)

    if intent == "expense":

        details = extract_partial_expense_details(question)

        pending = update_pending_expense(
            db=db,
            current_user=current_user,
            expense_details=details,
            language=language
        )

        if pending.amount is None:

            answer = (
                "आपने खर्च के बारे में बताया है। "
                "कृपया बताएं कि कितने रुपये खर्च हुए?"
                if language == "hi"
                else "You mentioned an expense. "
                     "Please tell me how much you spent."
            )

        elif pending.category is None:

            answer = (
                "राशि समझ गया। अब बताएं कि पैसे किस चीज़ पर खर्च हुए?"
                if language == "hi"
                else "I have the amount. What did you spend it on?"
            )

        else:

            expense = save_expense(
                db=db,
                current_user=current_user,
                expense_details={
                    "amount": pending.amount,
                    "title": pending.title or "Household expense",
                    "category": pending.category,
                    "note": pending.note or question
                }
            )

            clear_pending_expense(db, current_user)

            answer = (
                f"आपका {expense.amount} रुपये का "
                f"{expense.category} खर्च सफलतापूर्वक दर्ज कर दिया गया है।"
                if language == "hi"
                else f"Your expense of ₹{expense.amount} for "
                     f"{expense.category} has been recorded successfully."
            )

            return AssistantResponse(
                success=True,
                answer=answer,
                intent="expense",
                language=language,
                action_required=True
            )

        return AssistantResponse(
            success=True,
            answer=answer,
            intent="expense",
            language=language,
            action_required=False
        )

    # STEP 5: Handle other intents as before.
    answer = generate_response(
        intent=intent,
        language=language
    )

    return AssistantResponse(
        success=True,
        answer=answer,
        intent=intent,
        language=language,
        action_required=False
    )
