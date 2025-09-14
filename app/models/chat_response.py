from pydantic import BaseModel

class ChatResponse(BaseModel):
    user_message: str
    assistant_reply: str
    continue_chat: bool
