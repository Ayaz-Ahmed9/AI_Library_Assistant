import json
import os

class BookDatabase:

    def __init__(self):
        # database.py ki location lo
        base_path = os.path.dirname(os.path.abspath(__file__))

        # books.json ka complete path banao
        file_path = os.path.join(base_path, "data", "books.json")

        with open(file_path, "r", encoding="utf-8") as file:
            self.books = json.load(file)

    def get_all_books(self):
        return self.books


if __name__ == "__main__":
    db = BookDatabase()

    for book in db.get_all_books():
        print(book)