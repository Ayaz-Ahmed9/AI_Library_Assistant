from openai import OpenAI

# Apni OpenRouter API key yahan paste karo
API_KEY = "YOUR_OPENROUTER_API_KEY"

client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1",
)

try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {
                "role": "user",
                "content": "What is Python?"
            }
        ],
        max_tokens=100
    )

    print(response.choices[0].message.content)

except Exception as e:
    print("Error:", e)