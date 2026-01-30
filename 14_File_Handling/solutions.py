# Solutions – File Handling
import os
import csv
import json
import shutil
from pathlib import Path

# Helper to print section headers
def print_header(title):
    print(f"\n=== {title} ===")

# =============================================================================
# EASY LEVEL
# =============================================================================

# 1. Basic Write
print_header("Exercise 1: Basic Write")
filename = "my_info.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Alice\n")
    f.write("25\n")
print(f"Created {filename}")

# 2. Basic Read
print_header("Exercise 2: Basic Read")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 3. Append Mode
print_header("Exercise 3: Append Mode")
with open(filename, "a", encoding="utf-8") as f:
    f.write("I love Python!\n")

with open(filename, "r", encoding="utf-8") as f:
    print("Updated content:")
    print(f.read().strip())

# 4. Line Counting
print_header("Exercise 4: Line Counting")
poem_file = "poem.txt"
poem_content = """Rose is red,
Violet is blue,
Python is sweet,
And so are you.
Coding is fun!"""
with open(poem_file, "w", encoding="utf-8") as f:
    f.write(poem_content)

count = 0
with open(poem_file, "r", encoding="utf-8") as f:
    for line in f:
        count += 1
print(f"Lines in poem: {count}")

# 5. List to File
print_header("Exercise 5: List to File")
colors = ["Red", "Green", "Blue"]
with open("colors.txt", "w", encoding="utf-8") as f:
    # Adding newline to each color
    f.writelines(c + "\n" for c in colors)
print("Colors saved.")

# =============================================================================
# MEDIUM LEVEL
# =============================================================================

# 6. Copy File
print_header("Exercise 6: Copy File")
def copy_file(src, dst):
    try:
        with open(src, "r", encoding="utf-8") as f_src:
            content = f_src.read()
        with open(dst, "w", encoding="utf-8") as f_dst:
            f_dst.write(content)
        print(f"Copied {src} to {dst}")
    except FileNotFoundError:
        print(f"Error: {src} not found.")

copy_file("poem.txt", "poem_copy.txt")

# 7. File Statistics
print_header("Exercise 7: File Stats")
def file_stats(fname):
    try:
        with open(fname, "r", encoding="utf-8") as f:
            content = f.read()
            lines = content.split('\n') 
            if content and content[-1] == '\n': lines.pop() # accurate line count
            words = content.split()
        print(f"Chars: {len(content)}")
        print(f"Words: {len(words)}")
        print(f"Lines: {len(lines)}")
    except FileNotFoundError:
        print(f"Error: {fname} not found.")

file_stats("poem.txt")

# 8. Find and Replace
print_header("Exercise 8: Find and Replace")
with open("review.txt", "w", encoding="utf-8") as f:
    f.write("This is a bad movie. Really bad.")

with open("review.txt", "r", encoding="utf-8") as f:
    text = f.read()

new_text = text.replace("bad", "good")

with open("fixed_review.txt", "w", encoding="utf-8") as f:
    f.write(new_text)
print("Review fixed!")

# 9. Safe Open
print_header("Exercise 9: Safe Open")
def read_safe(fname):
    try:
        with open(fname, "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print(f"Error: {fname} not found.")

read_safe("ghost_file.txt")

# 10. CSV Writer
print_header("Exercise 10: CSV Writer")
with open("students.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Grade"])
    writer.writerow(["John", "A"])
    writer.writerow(["Doe", "B"])
    writer.writerow(["Smith", "A"])
print("CSV written.")

# 11. Log Parser
print_header("Exercise 11: Log Parser")
# Create dummy log
with open("server.log", "w", encoding="utf-8") as f:
    f.write("INFO: Started\nERROR: DB Fail\nINFO: Running\nERROR: Timeout\n")

print("Errors found:")
with open("server.log", "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith("ERROR"):
            print(line.strip())

# =============================================================================
# HARD LEVEL
# =============================================================================

# 12. Binary Copy
print_header("Exercise 12: Binary Copy")
# Generate a dummy binary file
with open("test.bin", "wb") as f:
    f.write(b'\x00\xFF\xAA\xBB')

# Copy it
with open("test.bin", "rb") as source:
    data = source.read()
    with open("test_copy.bin", "wb") as dest:
        dest.write(data)
print("Binary data copied.")

# 13. JSON Config
print_header("Exercise 13: JSON Config")
settings = {"volume": 80, "difficulty": "hard", "dark_mode": True}

with open("settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=4)

with open("settings.json", "r", encoding="utf-8") as f:
    loaded_settings = json.load(f)
    print(f"Loaded Volume: {loaded_settings['volume']}")

# 14. File Walker
print_header("Exercise 14: File Walker")
count = 0
for root, dirs, files in os.walk("."):
    for file in files:
        if count < 3: # Limit output
            # print(os.path.join(root, file))
            count += 1
print("(File walking demo suppressed to keep output clean)")

# 15. Large File Chunk Reader
print_header("Exercise 15: Chunk Reader")
def read_in_chunks(file_path, chunk_size=10): 
    with open(file_path, "r", encoding="utf-8") as f:
        while True:
            data = f.read(chunk_size)
            if not data:
                break
            yield data

print("Reading poem in chunks:")
for i, chunk in enumerate(read_in_chunks("poem.txt", chunk_size=10)):
    print(f"Chunk {i}: {repr(chunk)}")

# 16. Context Manager Class
print_header("Exercise 16: Custom Context Manager")
class LogWriter:
    def __init__(self, fname):
        self.fname = fname
        
    def __enter__(self):
        self.file = open(self.fname, 'w', encoding="utf-8")
        self.file.write("--- Start Logging ---\n")
        return self.file
    
    def __exit__(self, exc_type, exc_val, tb):
        self.file.write("\n--- End Logging ---\n")
        self.file.close()

with LogWriter("session.log") as log:
    log.write("User logged in.")
print("Session log created.")

# 17. Multi-File Search
print_header("Exercise 17: Multi-File Search")
def search_files(word, files):
    for fname in files:
        if not os.path.exists(fname): continue
        with open(fname, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, 1):
                if word in line:
                    print(f"Found '{word}' in {fname}:{line_no}")

search_files("Python", ["my_info.txt", "poem.txt", "colors.txt"])

# 18. Seek Reverse
print_header("Exercise 18: Read Last chars")
with open("poem.txt", "rb") as f: # Binary mode needed for seeking from end reliably
    try:
        f.seek(-10, 2) # 2 means SEEK_END
        last_10 = f.read()
        print(f"Last 10 bytes: {last_10}")
    except OSError:
        print("Seek failed (file might be too small).")

# =============================================================================
# BONUS
# =============================================================================

# 19. CSV to JSON
print_header("Exercise 19: CSV to JSON")
csv_data = []
if os.path.exists("students.csv"):
    with open("students.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            csv_data.append(row)
    
    with open("students.json", "w", encoding="utf-8") as f:
        json.dump(csv_data, f, indent=4)
    print("Converted CSV to JSON.")

# 20. Atomic Write (Concept)
print_header("Exercise 20: Atomic Write")
def write_atomic(fname, content):
    temp_name = fname + ".tmp"
    try:
        with open(temp_name, "w", encoding="utf-8") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno()) # Force write to disk
        os.replace(temp_name, fname) # Atomic replacement
        print(f"Atomically wrote to {fname}")
    except OSError as e:
        print(f"Atomic write failed: {e}")
        if os.path.exists(temp_name): os.remove(temp_name)

write_atomic("atomic.txt", "Important Data")

# 21. Directory Cleaner
print_header("Exercise 21: Directory Cleaner")
# Create dummy .tmp file
with open("dummy.tmp", "w") as f: f.write("Delete me")

# Clean
for file in os.listdir("."):
    if file.endswith(".tmp"):
        print(f"Deleting {file}...")
        os.remove(file)
print("Cleaner finished.")

# Cleanup derived files
files_to_clean = ["my_info.txt", "poem.txt", "colors.txt", "poem_copy.txt", 
                  "review.txt", "fixed_review.txt", "students.csv", "server.log",
                  "test.bin", "test_copy.bin", "settings.json", "session.log",
                  "students.json", "atomic.txt"]
for f in files_to_clean:
    if os.path.exists(f): os.remove(f)
print("\n(Cleanup complete)")
