import base64
import os
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = "claude-sonnet-5-5"


def load_prompt(name):
    path = BASE_DIR / "ai_engine" / "prompts" / f"{name}.txt"
    return path.read_text(encoding="utf-8")


def ask_claude(messages, prompt_name, max_tokens=1000):
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=load_prompt(prompt_name),
        messages=messages,
    )
    return response.content[0].text


def ask_claude_file(file_bytes, media_type, prompt_name, user_text, max_tokens=1800):
    data = base64.standard_b64encode(file_bytes).decode("utf-8")
    block_type = "document" if media_type == "application/pdf" else "image"
    content = [
        {"type": block_type, "source": {"type": "base64", "media_type": media_type, "data": data}},
        {"type": "text", "text": user_text},
    ]
    return ask_claude([{"role": "user", "content": content}], prompt_name, max_tokens)