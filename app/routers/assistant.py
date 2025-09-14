from fastapi import APIRouter, Request
from app.models.chat_response import ChatResponse
from app.services.chat_engine import generate_reply

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat_with_assistant(user_message: str, request: Request) -> ChatResponse:
    """
    Handles user messages and responds accordingly.
    Ends chat if user types 'end chat' or similar.
    """
    normalized = user_message.strip().lower()
    if normalized in {"end chat", "exit", "quit", "bye"}:
        return ChatResponse(
            user_message=user_message,
            assistant_reply="Thank you for chatting! Wishing you a productive day ahead.",
            continue_chat=False
        )

    reply = generate_reply(user_message)
    assistant_reply = f"{reply}\n\nIs there anything else I can help you with? If you're satisfied, feel free to type 'end chat' to close this conversation."

    return ChatResponse(
        user_message=user_message,
        assistant_reply=assistant_reply,
        continue_chat=True
    )
