from sqlalchemy.orm import Session

from app.models import Expense, User


def save_expense(
    db: Session,
    current_user: User,
    expense_details: dict
):

    expense = Expense(
        user_id=current_user.id,
        title=expense_details["title"],
        category=expense_details["category"],
        amount=expense_details["amount"],
        note=expense_details["note"]
    )

    try:

        db.add(expense)

        db.commit()

        db.refresh(expense)

        return expense

    except Exception:

        db.rollback()

        raise