from database import BookDatabase


class SearchEngine:

    def __init__(self):
        self.db = BookDatabase()
        self.books = self.db.get_all_books()

    # NEW: Get All Books
    def get_all_books(self):
        return self.books

    # Search by Book Name
    def search_by_name(self, name):

        results = []

        for book in self.books:
            if name.lower() in book["name"].lower():
                results.append(book)

        return results

    # Search by Author
    def search_by_author(self, author):

        results = []

        for book in self.books:
            if author.lower() in book["author"].lower():
                results.append(book)

        return results

    # Search by Category
    def search_by_category(self, category):

        results = []

        for book in self.books:
            if category.lower() in book["category"].lower():
                results.append(book)

        return results

    # Search by Price
    def search_by_price(self, price):

        results = []

        for book in self.books:
            if book["price"] <= price:
                results.append(book)

        return results

    # Search by Location
    def search_by_location(self, location):

        results = []

        for book in self.books:
            if location.lower() in book["location"].lower():
                results.append(book)

        return results


if __name__ == "__main__":

    search = SearchEngine()

    while True:

        print("\n========== AI Library Assistant ==========")
        print("1. Search by Book Name")
        print("2. Search by Author")
        print("3. Search by Category")
        print("4. Search by Price")
        print("5. Search by Location")
        print("6. Show All Books")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            books = search.search_by_name(input("Enter Book Name: "))

        elif choice == "2":
            books = search.search_by_author(input("Enter Author Name: "))

        elif choice == "3":
            books = search.search_by_category(input("Enter Category: "))

        elif choice == "4":
            books = search.search_by_price(int(input("Enter Maximum Price: ")))

        elif choice == "5":
            books = search.search_by_location(input("Enter Location: "))

        elif choice == "6":
            books = search.get_all_books()

        elif choice == "0":
            print("Thank you for using AI Library Assistant!")
            break

        else:
            print("Invalid Choice!")
            continue

        if books:
            print("\n📚 Books Found:\n")

            for book in books:
                print(f"Name      : {book['name']}")
                print(f"Author    : {book['author']}")
                print(f"Category  : {book['category']}")
                print(f"Price     : Rs. {book['price']}")
                print(f"Location  : {book['location']}")
                print(f"Available : {'Yes' if book['available'] else 'No'}")
                print("-" * 40)

        else:
            print("\n❌ No Books Found.")