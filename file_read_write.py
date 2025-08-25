# file_read_write.py
# This program reads a file called 'original.txt', modifies its content,
# and writes the modified content to a new file called 'modified.txt'.

# Step 1: Open the file to read
with open("original.txt", "r") as file:
    content = file.read()  # Read all text from the file

# Step 2: Modify the content
# Here we convert all text to uppercase as an example
modified_content = content.upper()

# Step 3: Write the modified content to a new file
with open("modified.txt", "w") as file:
    file.write(modified_content)

print("File has been read and modified successfully!")