from pydantic import BaseModel, Field
from typing import Literal


# =========================================================
# ASSISTANT REQUEST
# =========================================================

class AssistantRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=1000
    )

    language: Literal["hi", "en"] = "hi"


# ASSISTANT RESPONSE

class AssistantResponse(BaseModel):
    success: bool = True

    answer: str

    intent: Literal[
        "general",
        "expense",
        "banking",
        "scheme",
        "reminder",
        "unknown"
    ] = "general"

    language: Literal["hi", "en"] = "hi"

    action_required: bool = False