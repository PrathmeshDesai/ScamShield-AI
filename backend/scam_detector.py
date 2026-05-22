from openai import OpenAI
from dotenv import load_dotenv

from pathlib import Path
import os

# Load .env
BASE_DIR = Path(__file__).resolve().parent.parent

env_path = BASE_DIR / ".env"

load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENROUTER_API_KEY")

# OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

def detect_scam(message):

    try:

        prompt = f"""
        Analyze this suspicious message.

        Return in this format:

        Scam Type: <type>
        Risk Score: <score>/10
        Explanation: <short explanation>

        Message:
        {message}
        """

        response = client.chat.completions.create(

            model="openai/gpt-3.5-turbo",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error analyzing message: {str(e)}"