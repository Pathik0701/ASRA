from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.assistant import AssistantRequest, AssistantResponse

from app.services.intent_service import detect_intent
from app.services.assistant_service import generate_response
from app.services.expense_parser import extract_expense_details
from app.services.expense_service import save_expense

from app.database.connection import get_db
from app.dependencies import get_current_user
from app.models import User


router = APIRouter(
    prefix="/assistant",
    tags=["Assistant"]
)


# =========================================================
# ASSISTANT ENDPOINT
# =========================================================

@router.post("/ask", response_model=AssistantResponse)
def ask_assistant(
    request: AssistantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # -----------------------------------------------------
    # STEP 1: DETECT INTENT
    # -----------------------------------------------------

    intent = detect_intent(request.question)


    # -----------------------------------------------------
    # STEP 2: HANDLE EXPENSE
    # -----------------------------------------------------

    if intent == "expense":

        expense_details = extract_expense_details(
            request.question
        )

        # AMOUNT NOT FOUND
        if expense_details is None:

            if request.language == "hi":

                answer = (
                    "आपने खर्च के बारे में बताया है, लेकिन "
                    "राशि नहीं बताई। कृपया बताएं कि "
                    "कितने रुपये खर्च हुए?"
                )

            else:

                answer = (
                    "You mentioned an expense, but I couldn't "
                    "find the amount. Please tell me how much "
                    "you spent."
                )

            return AssistantResponse(
                success=True,
                answer=answer,
                intent="expense",
                language=request.language,
                action_required=False
            )


        # -------------------------------------------------
        # SAVE EXPENSE TO DATABASE
        # -------------------------------------------------

        expense = save_expense(
            db=db,
            current_user=current_user,
            expense_details=expense_details
        )


        # -------------------------------------------------
        # CONFIRMATION RESPONSE
        # -------------------------------------------------

        if request.language == "hi":

            answer = (
                f"आपका {expense.amount} रुपये का "
                f"{expense.category} खर्च सफलतापूर्वक "
                f"दर्ज कर दिया गया है।"
            )

        else:

            answer = (
                f"Your expense of ₹{expense.amount} for "
                f"{expense.category} has been recorded successfully."
            )


        return AssistantResponse(
            success=True,
            answer=answer,
            intent="expense",
            language=request.language,
            action_required=True
        )


    # -----------------------------------------------------
    # STEP 3: HANDLE OTHER INTENTS
    # -----------------------------------------------------

    answer = generate_response(
        intent=intent,
        language=request.language
    )


    # -----------------------------------------------------
    # STEP 4: RETURN RESPONSE
    # -----------------------------------------------------

    return AssistantResponse(
        success=True,
        answer=answer,
        intent=intent,
        language=request.language,
        action_required=False
    )