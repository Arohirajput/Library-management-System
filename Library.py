books = []

while True:
    print("\n--- Library Management system---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter ypu choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        book.append({"name": book,"issued":False})
        print("book added succesfully!")

    elif choice == "2":
        for book in books:
            status = "Issued" if book ["issued"]
else "Available"
        print(book["name"],"-",status)

    elif choice = "3":
        name = input("Enter book name:")
        found = False

    for book in books:
        if book ["name"].lower()==name.lower():
            print("Book Find!")
            found = True

    if not found:
        print("Book not found!")

elif choice == "4":
    name = input("Enter book name:")
     
    for book in books:
        if book ["name"].lower() == name.lower()
        if  not book ["issued"]:
            book ["issued"] = True
            print("Book issued!")
        else:
            print("Already issued!")
        break
    else:
        print("Book not found!")

elif choice == "5":
    name = input("Enter book name:")

    for book in books:
        if book ["name"].lower() == name.lower() and book ["issued"]:
            book["issued"] = False
            print("Book returned!")
            break
    else:
        print("Book not found or not issued!")
    
    elif choice == "6":
        print("THANK YOU!")
        break

    else:
        print("Invalid choice!")

