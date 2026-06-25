while True:
    print("----------------------------")
    print("Food Order Management System")
    print("1. Add Food")
    print("2. View Food")
    print("3. Update Food")
    print("4. List Food")
    print("5. Exit")

    choice=int(input("Enter your choice-->"))

    if choice == 1:
        print("Add Food")

    elif choice ==2:
        print("View Food")

    elif choice ==3:
        print("Update Food")
        
    elif choice ==4:
        print("List Food")
        
    elif choice ==5:
        print("Exit")
        break
    else:
        print("Invalid Choice")
     
    
