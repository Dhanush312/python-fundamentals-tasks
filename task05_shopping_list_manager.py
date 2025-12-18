# Shopping list Manager
# This program allows users to manage a shopping list through a command-line interface.
# Users can add items, remove items, view the list, and clear the list.
# The program continues to run until the user chooses to exit.

shopping_list = []

while True:
    print("1. Add item")
    print("2. Remove item")
    print("3. View list")
    print("4. Clear list")
    print("5. Exit") 
    
    choice = input("Choose an option (1-5): ")  

    if choice == "1":
        item = input("Enter the item to add: ")
        shopping_list.append(item)
        print(f"{item} added to the list.")     
    elif choice == "2":
        item = input("Enter the item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} removed from the list.")
        else:
            print(f"{item} not found in the list.")
    elif choice == "3":
        print("Shopping List:")
        for i, item in enumerate(shopping_list, start=1):
            print(f"{i}. {item}")
    elif choice == "4":
        shopping_list.clear()
        print("Shopping list cleared.")
    elif choice == "5":
        print("Exiting the program.")
        break 
    else:
        print("Invalid choice. Please try again.") 

