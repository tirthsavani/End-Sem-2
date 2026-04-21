# Copy file content and convert to uppercase

# Open source file in read mode
with open("source.txt", "r") as src:
    content = src.read()

# Convert content to uppercase
content_upper = content.upper()

# Write to destination file
with open("destination.txt", "w") as dest:
    dest.write(content_upper)

print("File copied successfully with uppercase conversion.")