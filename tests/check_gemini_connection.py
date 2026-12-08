
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Hello! Introduce yourself in one sentence."
    )

    print(response.text)

finally:
    client.close()
