def explain_book(book):

    explanation = f"""
📖 Why this result?

✔ Book Name matched your search.

✔ Author: {book['author']}

✔ Category: {book['category']}

✔ This book is located at {book['location']}.

✔ Price is Rs. {book['price']}.

✔ Availability: {"Available" if book["available"] else "Not Available"}.
"""

    return explanation