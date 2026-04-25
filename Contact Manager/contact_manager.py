contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")

    contacts.append({"name": name, "phone": phone, "email": email})
    print("✅ Contact added!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    for i, c in enumerate(contacts):
        print(f"{i+1}. {c['name']} | {c['phone']} | {c['email']}")

def search_contact():
    name = input("Enter name to search: ")
    found = False

    for c in contacts:
        if name.lower() in c["name"].lower():
            print(c)
            found = True

    if not found:
        print("❌ Not found")

def delete_contact():
    view_contacts()
    index = int(input("Enter number to delete: ")) - 1

    if 0 <= index < len(contacts):
        contacts.pop(index)
        print("✅ Deleted")
    else:
        print("❌ Invalid")

while True:
    print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        break
    else:
        print("Invalid choice")