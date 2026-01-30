# Comprehensive Examples of File Handling in Python

import os
import csv
import json
from pathlib import Path

# ==========================================
# 1. The Basics: Writing and Reading
# ==========================================
print("=== 1. Basic Read/Write ===")

# Writing to a file using 'with' (Context Manager) - Best Practice!
# 'w' mode overwrites existing content.
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Hello, World!\n")
    f.write("File handling is essential.\n")

# Reading from a file
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(f"Content read:\n{content}")

# Appending to a file
# 'a' mode adds to the end, doesn't overwrite.
with open("example.txt", "a", encoding="utf-8") as f:
    f.write("This line is appended.\n")


# ==========================================
# 2. Reading Techniques
# ==========================================
print("\n=== 2. Reading Techniques ===")

with open("example.txt", "r", encoding="utf-8") as f:
    # Method A: Read all at once (good for small files)
    # print(f.read()) 
    
    # Method B: Read line by line (memory efficient)
    # print(f.readline())
    
    # Method C: Read into list
    # lines = f.readlines()
    
    # Method D: Iterating over file object (Best for large files)
    print("Iterating over lines:")
    for i, line in enumerate(f, 1):
        print(f"Line {i}: {line.strip()}")


# ==========================================
# 3. Binary Files (Images, Audio, etc.)
# ==========================================
print("\n=== 3. Binary Files ===")

# Create a dummy binary file (bytes)
with open("data.bin", "wb") as f:
    f.write(b'\xDE\xAD\xBE\xEF')

# Read binary
with open("data.bin", "rb") as f:
    data = f.read()
    print(f"Binary data: {data}")
    print(f"Hex: {data.hex()}")


# ==========================================
# 4. Structured Data: JSON
# ==========================================
print("\n=== 4. JSON Handling ===")

user_data = {
    "name": "Alice",
    "role": "Developer",
    "languages": ["Python", "Rust"],
    "active": True
}

# Write JSON
with open("user.json", "w") as f:
    json.dump(user_data, f, indent=4) # indent makes it pretty

# Read JSON
with open("user.json", "r") as f:
    loaded_data = json.load(f)
    print(f"Loaded Name: {loaded_data['name']}")


# ==========================================
# 5. Structured Data: CSV
# ==========================================
print("\n=== 5. CSV Handling ===")

# WRite CSV
with open("scores.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Score"]) # Header
    writer.writerow(["Bob", 85])
    writer.writerow(["Charlie", 92])

# Read CSV
with open("scores.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(f"Row: {row}")


# ==========================================
# 6. Modern Paths with pathlib
# ==========================================
print("\n=== 6. pathlib (Modern Approach) ===")

p = Path("folder_demo")
p.mkdir(exist_ok=True) # Create folder

file_path = p / "demo.txt" # Path slicing!
file_path.write_text("Created with pathlib!", encoding="utf-8")

if file_path.exists():
    print(f"Read from {file_path}: {file_path.read_text()}")

# Cleanup (so we don't leave mess)
import shutil
if p.exists(): shutil.rmtree(p)
if os.path.exists("example.txt"): os.remove("example.txt")
if os.path.exists("data.bin"): os.remove("data.bin")
if os.path.exists("user.json"): os.remove("user.json")
if os.path.exists("scores.csv"): os.remove("scores.csv")
