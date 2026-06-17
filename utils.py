import os
from openai import OpenAI

OPENAI_API_KEY = None  # placeholder, loaded at call time

def get_openai_client():
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return None
    return OpenAI(api_key=key)

def generate_mindscript(entry: str) -> str:
    client = get_openai_client()
    if client is None:
        return "Error: OPENAI_API_KEY is not set. Please set it in the Space's secrets to enable inference."
    from prompts import SYSTEM_PROMPT, USER_TEMPLATE
    user_msg = USER_TEMPLATE.format(entry=entry)
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Error generating response: {str(e)}"