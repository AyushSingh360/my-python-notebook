# Common Beginner Mistakes in File Handling

import os

print("\n=== Mistake 1: Not closing files (Resource Leak) ===")
# Incorrect:
# f = open("test.txt", "w")
# f.write("data")
# (no f.close()) -> File might stay locked or data not flushed.

# Fixed:
with open("test.txt", "w") as f:
    f.write("Safe and sound.")
print("Use 'with' statement to ensure files are closed automatically.\n")


print("=== Mistake 2: Wrong File Mode ===")
# Incorrect:
# with open("test.txt", "r") as f:
#     f.write("Fail")  # Raises UnsupportedOperation

# Fixed:
# Know your modes: 'r' (Read), 'w' (Write/Overwrite), 'a' (Append)
with open("test.txt", "a") as f:
    f.write(" Appended data.")
print("Check your mode: 'r' for read, 'w' for write, 'a' for append.\n")


print("=== Mistake 3: Hardcoded Paths ===")
# Incorrect:
# path = "C:\\Users\\Bob\\Downloads\\file.txt" # Fails on Mac/Linux or other Users

# Fixed:
# Use os.path.join or pathlib
path = os.path.join("folder", "file.txt")
print(f"Portable path: {path}\n")


print("=== Mistake 4: Missing Encoding (Unicode Error) ===")
# Incorrect (on Windows, default is often cp1252, not utf-8):
# with open("emoji.txt", "w") as f:
#     f.write("🌟") # Might crash or look like garbage later

# Fixed:
with open("emoji.txt", "w", encoding="utf-8") as f:
    f.write("🌟") 
print("Always specify encoding='utf-8' for text files!\n")


print("=== Mistake 5: Modifying file while iterating ===")
# Incorrect:
# with open("test.txt", "r+") as f:
#     for line in f:
#         if "bad" in line:
#             f.write("good") # Messes up the file pointer & reading process!

# Fixed: Read all first, then write; or write to a new file.
print("Don't write to a text file while iterating over it.\n")

if os.path.exists("test.txt"): os.remove("test.txt")
if os.path.exists("emoji.txt"): os.remove("emoji.txt")

