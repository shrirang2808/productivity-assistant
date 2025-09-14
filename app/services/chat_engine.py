from openai import AzureOpenAI
from app.utils.env_loader import AZURE_API_KEY, AZURE_ENDPOINT, AZURE_API_VERSION, CHAT_MODEL

client = AzureOpenAI(
    api_key=AZURE_API_KEY,
    api_version=AZURE_API_VERSION,
    azure_endpoint=AZURE_ENDPOINT
)

def generate_reply(user_message: str) -> str:
    """
    Generates a conversational reply using Azure OpenAI.
    """
    prompt = f"""
    You are a helpful productivity assistant. Respond to the user's message in a friendly and professional tone.
    Message: {user_message}
    """
    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content
