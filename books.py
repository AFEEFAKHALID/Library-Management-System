books = []

def add_book():
    book_id = input("Book ID: ")
    title = input("Title: ")
    author = input("Author: ")

    if not book_id:
        print("Book ID cannot be empty")
        return

    books.append({
        "id": book_id,
        "title": title,
        "author": author
    })

    print("Book Added")

def view_books():
    if not books:
        print("No Books Available")
        return

    for book in books:
        print(book)

def delete_book():
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            print("Book Deleted")
            return

    print("Book Not Found")