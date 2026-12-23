from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from app.models import PendingExpense, User


# =========================================================
# GET PENDING EXPENSE
# =========================================================

def get_pending_expense(
    db: Session,
    current_user: User
):

    return (
        db.query(PendingExpense)
        .filter(
            PendingExpense.user_id == current_user.id
        )
        .first()
    )


# =========================================================
# CREATE OR UPDATE PENDING EXPENSE
# =========================================================

def update_pending_expense(
    db: Session,
    current_user: User,
    expense_details: dict,
    language: str = "hi"
):

    pending = get_pending_expense(
        db,
        current_user
    )

    try:

        if pending is None:

            pending = PendingExpense(
                user_id=current_user.id,
                language=language
            )

            db.add(pending)

        # Update only fields that were actually detected

        if expense_details.get("amount") is not None:
            pending.amount = expense_details["amount"]

        if expense_details.get("title") is not None:
            pending.title = expense_details["title"]

        if expense_details.get("category") is not None:
            pending.category = expense_details["category"]

        if expense_details.get("note"):

            if pending.note:
                pending.note += " | " + expense_details["note"]
            else:
                pending.note = expense_details["note"]

        pending.language = language

        pending.updated_at = func.now()

        db.commit()
        db.refresh(pending)

        return pending

    except Exception:

        db.rollback()
        raise


# =========================================================
# CLEAR PENDING EXPENSE
# =========================================================

def clear_pending_expense(
    db: Session,
    current_user: User
):

    pending = get_pending_expense(
        db,
        current_user
    )

    if pending is None:
        return

    try:

        db.delete(pending)
        db.commit()

    except Exception:

        db.rollback()
        raise