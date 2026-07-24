from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

try:
    response = client.models.generate_content(
        model="models/gemini-2.0-flash",
        contents="Say Hello"
    )

    print("SUCCESS!")
    print(response.text)

except Exception as e:
    print("ERROR:")
    print(type(e).__name__)
    print(e)