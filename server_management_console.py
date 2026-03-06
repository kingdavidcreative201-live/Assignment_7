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

def option4():
    """Exit the program."""
    print("")
    print("Goodbye!")
    return True  # Signal to exit


def invalid_choice():
    """Handle invalid menu selections."""
    print("")
    print("Invalid choice. Please enter 1, 2, 3, or 4.")

jumpTable = {
    '1': option1,
    '2': option2,
    '3': option3,
    '4': option4,
}


# ============================================================================
# Slide 42: runCommand uses jump table lookup
# ============================================================================

def runCommand(command):
    """
    Execute command using jump table lookup.
    Slide 42 simplified version.
    """
    # Get function from jump table, default to invalid_choice if not found
    command_function = jumpTable.get(command, invalid_choice)
    
    # Execute the function and return result (True if should exit)
    return command_function()


def main():
    """Main function with event loop using jump table."""
    while True:
        show_menu()
        choice = input("Enter choice (1-4): ")
        
        # Use jump table instead of if-elif chain
        should_exit = runCommand(choice)
        
        if should_exit:
            break
        
        print("")

# Run main only if this file is executed directly
if __name__ == "__main__":
    main()