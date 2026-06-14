members = []

def add_member():
    member_id = input("Member ID: ")
    name = input("Name: ")

    members.append({
        "id": member_id,
        "name": name
    })

    print("Member Added")

def view_members():
    for member in members:
        print(member)

def delete_member():
    member_id = input("Member ID: ")

    for member in members:
        if member["id"] == member_id:
            members.remove(member)
            print("Member Deleted")
            return