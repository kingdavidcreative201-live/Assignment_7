# server_management_console.py
# Event-driven menu program

def show_menu():
    """Display menu options."""
    print("")
    print("===== SERVER MANAGEMENT CONSOLE =====")
    print("1. View Server Status")
    print("2. Restart Service")
    print("3. Check Disk Usage")
    print("4. Exit")
    print("=====================================")


def option1():
    """View server status."""
    print("")
    print("--- Server Status ---")
    print("Server is RUNNING")
    print("CPU: 25%")
    print("Memory: 40%")


def option2():
    """Restart a service."""
    print("")
    service = input("Enter service name to restart: ")
    print("Restarting " + service + "...")
    print("Service restarted successfully.")


def option3():
    """Check disk usage."""
    print("")
    print("--- Disk Usage ---")
    print("C: Drive - 60% full")
    print("D: Drive - 30% full")


def main():
    """Main function with event loop."""
    while True:
        show_menu()
        choice = input("Enter choice (1-4): ")
        
        if choice == "1":
            option1()
        elif choice == "2":
            option2()
        elif choice == "3":
            option3()
        elif choice == "4":
            print("")
            print("Goodbye!")
            break
        else:
            print("")
            print("Invalid choice. Please enter 1, 2, 3, or 4.")
        
        print("")


# Run main only if this file is executed directly
if __name__ == "__main__":
    main()