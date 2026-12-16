def welcome_menu():
    while True:
        print("\n" + "=" * 30)
        print("CONTACT BOOK".center(30))
        print("=" * 30)
        print("1. View Contacts")
        print("2. Add New Contact")
        print("3. Search Contact")
        print("4. Remove Contact")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()
        if choice in {"1", "2", "3", "4", "5"}:
            return choice
        print("Invalid option. Please select a number from 1 to 5.")


def exit_program():
    print("Goodbye!")
    raise SystemExit


def view_contact(contact_book):
    if len(contact_book) == 0:
        return "Contact Book is empty. Add a new contact!"

    for name, info in contact_book.items():
        print("=" * 20)
        print(f"Contact Name: {name}")
        print(f"Contact Number: {info.get('phone_number')}")
        print("=" * 20)
        email = info.get("email")
        if email:
            print(f"Email: {email}")
        else:
            print("No Email")


def search(contact_book):
    name = input("Enter contact name: ").strip().capitalize()
    if name in contact_book:
        info = contact_book[name]
        print(f"Contact Name: {name}")
        print(f"Contact Number: {info.get('phone_number')}")
        print(f"Email: {info.get('email') or 'No Email'}")
    else:
        print(f"Contact Name: '{name}' does not exist")


def add(contact_book):
    name = input("Enter new contact name: ").strip().capitalize()
    new_number = input("Enter contact number: ").strip()
    new_email = input("Enter contact email: ").strip()
    contact_book[name] = {"phone_number": new_number, "email": new_email}
    print(f"Added {name} - {new_number} - {new_email}")


def remove(contact_book):
    name = input("Enter contact name: ").strip().capitalize()
    if name in contact_book:
        info = contact_book[name]
        print(f"Contact Name: {name}")
        print(f"Contact Number: {info.get('phone_number')}")
        print(f"Email: {info.get('email') or 'No Email'}")
        print("=" * 24)
        follow_up = input("Are you sure? Yes/No: ").strip().lower()
        if follow_up == "yes":
            contact_book.pop(name)
            return f"Contact name {name} removed!"
        return f'Contact name "{name}" not deleted!'

    return "Contact name not found"


def main():
    contact_book = {}

    while True:
        choice = welcome_menu()
        if choice == "1":
            message = view_contact(contact_book)
            if message:
                print(message)
        elif choice == "2":
            add(contact_book)
        elif choice == "3":
            search(contact_book)
        elif choice == "4":
            print(remove(contact_book))
        else:
            exit_program()


if __name__ == "__main__":
    main()
