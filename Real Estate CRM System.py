# Main Menu


def main():
    while True:
        print("\n===============================")
        print("    REAL ESTATE CRM SYSTEM     ")
        print("===============================")
        print("1. Add New Customer")
        print("2. View All Customers")
        print("3. Update Customer Status")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            add_lead()
        elif choice == '2':
            view_leads()
        elif choice == '3':
            update_status()
        elif choice == '4':
            print("Thank you! Exiting the program.")
            break
        else:
            print("❌ Invalid option! Please enter a number between 1 and 4.")

# Start the program
if __name__ == "__main__":
    main()
