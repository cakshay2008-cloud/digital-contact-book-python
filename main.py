contacts = {}

while True:
    print("\n====digital contact book====")
    print("1. add contacts")
    print("2. show contacts")
    print("3. search contacts")
    print("4. update contacts")
    print("5. delete contacts")
    print("6. exit")

    choice = input("enter your choice:")

    if choice == "1":

        name = input("enter contact name:")
        phone = input("enter phone number:")
        email = input("enter email:")

        contacts[name] = {
            "phone" : phone,
            "email" : email
        }

        print("contact added successfully")

    elif choice == "2":
        if len(contacts) == 0:
            print("no contacts in digital book")

        else:
            for name, detail in contacts.items():
                print("\nname=",name)
                print("phone:",detail["phone"])
                print("email:",detail["email"])

    elif choice == "3":
        name = input("enter contact name to search:")

        if name in contacts:
            print("\nname=",name)
            print("phone:",contacts[name]["phone"])
            print("email:",contacts[name]["email"])

        else:
            print("contact not found")

    elif choice == "4":
        name = input("enter contact name to update:")

        if name in contacts:

            phone = input("enter new phone number:")
            email = input("enter new email:")

            contacts[name]["phone"] = phone
            contacts[name]["email"] = email

            print("contact update successfully")

        else:
            print("contact not found")

    elif choice == "5":
        name = input("enter contact name to delete:")

        if name in contacts:
            del contacts[name]
            print("contact delete successfully")

        else:
            print("contact not found")

    elif choice == "6":
        print("thank you for using digital contact book")
        break

    else:
        print("invalid choice")