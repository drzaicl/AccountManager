import json
accounts = []
try:
    with open("accounts.json", "r") as f:
        accounts = json.load(f)
except FileNotFoundError:
    accounts = []
    pass

while True:
    print("=== Account Manager ===")
    choise = int(input("Please choose an option: \n1. Add account \n2. Show all accounts \n3. Search for account \n4. Delete account"
                       "\n5. Exit"))

    if choise == 1:
        name = input("Name: ")
        last = input("Last name: ")
        email = input("Email: ")
        password = input("Password: ")

        account = {
            "name": name,
            "last": last,
            "email": email,
            "password": password
        }

        accounts.append(account)

        with open("accounts.json", "w") as f:
            json.dump(accounts, f, indent=4)

        print("Account added!")

    elif choise == 2:
        if len(accounts) == 0:
            print("No accounts found")
        else:
            for i, acc in enumerate(accounts, start=1):
                print(f"{acc['name']} {acc['last']} | {acc['email']}")


    elif choise == 3:
        search = input("Enter email or name: ")

        found = False
        count = 0

        for acc in accounts:
            if search.lower() in acc["name"].lower() or search.lower() in acc["email"].lower():
                print(f"{acc['name']} {acc['last']} | {acc['email']}")
                found = True
                count += 1
                print(f"Found {count} result(s)")

        if count > 0:
            print(f"Found {count} result(s)")
        else:
            print("No account found")



    elif choise == 4:
        if len(accounts) == 0:
            print("No accounts found")
        else:
            for i, acc in enumerate(accounts, start=1):
                print(f"{acc['name']} {acc['last']} | {acc['email']}")

            num = int(input("Which account would you like to delete? "))
            index = num - 1

            if 0 <= index < len(accounts):
                accounts.pop(index)

                with open("accounts.json", "w") as f:
                    json.dump(accounts, f, indent=4)

                print("Successfully deleted account!")
            else:
                print("Invalid input")

    elif choise == 5:
        break