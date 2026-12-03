def Option_select_user():
    i = 1
    while i:
        # Function to select a user option
        print("Please select an option:")
        print("1. Option A") # Enter account
        print("2. Option B") # Register account
        print("3. Option C") # Exit
        
        choice = input("Enter your choice (1-3): ")
        if choice == '1':
            print("You selected Option A.")
            pass
            
            # Add logic for Option A
        elif choice == '2':
            print("You selected Option B.")
            # Add logic for Option B
        elif choice == '3':
            print("You selected Option C.")
            # Add logic for Option C
            break
        else:
            print("Invalid choice. Please try again.")