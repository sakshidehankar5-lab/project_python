import json
import os
import csv

FILE = "contacts.json"


def load_contacts():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                content = f.read().strip()
                if not content:
                    return {}
                return json.loads(content)
        except json.JSONDecodeError:
            return {}
    return {}


def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    contacts = load_contacts()

    # duplicate check
    if name in contacts:
        print("Contact already exists!")
        return

    # phone validation
    if not phone.isdigit() or len(phone) != 10:
        print("Invalid phone number!")
        return

    contacts[name] = {
        "phone": phone,
        "email": email
    }

    save_contacts(contacts)
    print("Contact added successfully.")


def search_contact():
    name = input("Enter name to search: ")
    contacts = load_contacts()

    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
    else:
        print("Contact not found.")


def search_by_phone():
    phone = input("Enter phone number: ")
    contacts = load_contacts()

    for name, info in contacts.items():
        if info["phone"] == phone:
            print("Name:", name)
            print("Email:", info["email"])
            return

    print("Contact not found.")


def delete_contact():
    name = input("Enter name to delete: ")
    contacts = load_contacts()

    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Contact not found.")


def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts found.")
        return

    print("\nContact List")
    print("----------------")

    for name, info in contacts.items():
        print(name, "-", info["phone"], "-", info["email"])


def export_csv():
    contacts = load_contacts()

    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])

        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"]])

    print("Contacts exported to contacts.csv")


def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. View Contacts")
        print("5. Search by Phone")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            delete_contact()

        elif choice == "4":
            view_contacts()

        elif choice == "5":
            search_by_phone()

        elif choice == "6":
            export_csv()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()


#contanct unice idemtityfy each recorde in the database
#Data structure (dictionary)
#File handling
#Validation logic
