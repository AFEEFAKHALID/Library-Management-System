records = []

def borrow_book():
    member_id = input("Member ID: ")
    book_id = input("Book ID: ")

    records.append({
        "member": member_id,
        "book": book_id
    })

    print("Book Borrowed")

def view_records():
    for record in records:
        print(record)