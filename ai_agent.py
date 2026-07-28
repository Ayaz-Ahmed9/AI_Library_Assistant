from openai import OpenAI

from config import OPENROUTER_API_KEY
from search_engine import SearchEngine
from explain import explain_book

# OpenRouter Client
client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)

search = SearchEngine()


def ask_ai(question):
    """
    AI Library Assistant
    """

    question = question.strip().lower()

    # Show All Books
    if question in [
        "show all books",
        "all books",
        "show library",
        "library",
        "display all books"
    ]:

        books = search.get_all_books()

        answer = "📚 Library Books\n\n"

        for book in books:
            answer += f"""
Name: {book['name']}
Author: {book['author']}
Price: Rs. {book['price']}
Location: {book['location']}
Category: {book['category']}
Available: {'Yes' if book['available'] else 'No'}

----------------------------------------
"""

        return answer

    # Search Book by Name
    books = search.search_by_name(question)

    if books:

        answer = "📚 Book Found!\n\n"

        for book in books:

            answer += f"""
Name: {book['name']}
Author: {book['author']}
Price: Rs. {book['price']}
Location: {book['location']}
Category: {book['category']}
Available: {'Yes' if book['available'] else 'No'}

"""

            answer += explain_book(book)

        return answer

    # Ask AI
    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            max_tokens=500,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI Library Assistant."
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"⚠️ Error:\n\n{e}"


if __name__ == "__main__":

    print("🤖 AI Library Assistant")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            print("Good Bye!")
            break

        answer = ask_ai(question)

        print("\nAI:")
        print(answer)
        print("-" * 50)