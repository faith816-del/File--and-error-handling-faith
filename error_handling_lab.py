# error_handling_lab.py
# This program asks the user for a filename and tries to read it.
# It handles errors if the file doesn't exist or cannot be read.

# Step 1: Ask user for filename
filename = input("Enter the filename you want to read: ")

# Step 2: Try to open and read the file
try:
    with open(filename, "r") as file:
        content = file.read()
    print("\nFile content:")
    print(content)

# Step 3: Handle file not found error
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")

# Step 4: Handle permission errors
except PermissionError:
    print(f"Error: You do not have permission to read '{filename}'.")

# Step 5: Handle any other unexpected errors
except Exception as e:
    print(f"An unexpected error occurred: {e}")