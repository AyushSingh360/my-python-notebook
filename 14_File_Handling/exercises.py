# Exercises – File Handling
import os
import csv
import json
from pathlib import Path

# Helper to print section headers
def print_header(title):
    print(f"\n=== {title} ===")

# =============================================================================
# EASY LEVEL
# =============================================================================

def exercise_1():
    """
    1. Basic Write
    Write a script that creates a file named `my_info.txt` and writes your name and age 
    on separate lines using the `with` statement.
    """
    print_header("Exercise 1: Basic Write")
    # Write your code here
    pass

def exercise_2():
    """
    2. Basic Read
    Read the `my_info.txt` file you just created and print its content line by line.
    """
    print_header("Exercise 2: Basic Read")
    # Write your code here
    pass

def exercise_3():
    """
    3. Append Mode
    Open `my_info.txt` in append mode and add "I love Python!" as a new line. 
    Verify the change by reading it again.
    """
    print_header("Exercise 3: Append Mode")
    # Write your code here
    pass

def exercise_4():
    """
    4. Line Counting
    Create a file `poem.txt` with at least 5 lines of text. 
    Write a script to count how many lines are in the file.
    """
    print_header("Exercise 4: Line Counting")
    # Write your code here
    pass

def exercise_5():
    """
    5. List to File
    Given a list `colors = ["Red", "Green", "Blue"]`, write each color to a new file 
    `colors.txt`, ensuring each is on a new line (use writelines or loop).
    """
    print_header("Exercise 5: List to File")
    # Write your code here
    pass

# =============================================================================
# MEDIUM LEVEL
# =============================================================================

def exercise_6():
    """
    6. Copy File
    Write a function `copy_file(source, destination)` that reads content from source 
    and writes it to destination.
    """
    print_header("Exercise 6: Copy File")
    # Write your code here
    pass

def exercise_7():
    """
    7. File Statistics
    Write a script that reads a text file and prints:
    - Total characters
    - Total words
    - Total lines
    """
    print_header("Exercise 7: File Statistics")
    # Write your code here
    pass

def exercise_8():
    """
    8. Find and Replace
    Write a script that reads a file `review.txt`, replaces all occurrences of "bad" 
    with "good", and saves it to a NEW file `fixed_review.txt`.
    """
    print_header("Exercise 8: Find and Replace")
    # Write your code here
    pass

def exercise_9():
    """
    9. Safe Open (Error Handling)
    Write a function `read_safe(filename)` that attempts to open a file. 
    If it doesn't exist, print "File not found" instead of crashing.
    """
    print_header("Exercise 9: Safe Open")
    # Write your code here
    pass

def exercise_10():
    """
    10. CSV Writer
    Use the `csv` module to create `students.csv`. 
    Write a header "Name,Grade" and add 3 rows of data.
    """
    print_header("Exercise 10: CSV Writer")
    # Write your code here
    pass

def exercise_11():
    """
    11. Log Parser
    Create a temporary `server.log` with lines like "INFO: Started", "ERROR: Crash". 
    Write a script to read it and print ONLY lines starting with "ERROR".
    """
    print_header("Exercise 11: Log Parser")
    # Write your code here
    pass

# =============================================================================
# HARD LEVEL
# =============================================================================

def exercise_12():
    """
    12. Binary Copy
    Write a script to copy any binary file (e.g., create a dummy .bin file) 
    to a copy. *Hint: Use mode 'rb' and 'wb'.*
    """
    print_header("Exercise 12: Binary Copy")
    # Write your code here
    pass

def exercise_13():
    """
    13. JSON Config Store
    Create a dictionary representing game settings (volume, difficulty). 
    Save it to `settings.json`. Then, load it back and print the "volume".
    """
    print_header("Exercise 13: JSON Config")
    # Write your code here
    pass

def exercise_14():
    """
    14. File Walker
    Use `os.walk()` to list ALL files in the current directory (and subdirectories).
    Print their paths.
    """
    print_header("Exercise 14: File Walker")
    # Write your code here
    pass

def exercise_15():
    """
    15. Large File Chunk Reader
    Write a generator function that reads a file in chunks of 10 bytes (for demo). 
    Use it to read `poem.txt`.
    """
    print_header("Exercise 15: Chunk Reader")
    # Write your code here
    pass

def exercise_16():
    """
    16. Context Manager Class
    Create a class `LogWriter` that opens a file in `__enter__` and writes "Start Logging" 
    and in `__exit__` writes "End Logging" and closes it.
    """
    print_header("Exercise 16: Context Manager Class")
    # Write your code here
    pass

def exercise_17():
    """
    17. Multi-File Search
    Write a function that takes a word and a list of filenames. 
    It should search the word in all files and print the filename and line number where found.
    """
    print_header("Exercise 17: Multi-File Search")
    # Write your code here
    pass

def exercise_18():
    """
    18. File Seek/Tell Reverse
    Write a script that reads the LAST 10 characters of a file without reading the whole file. 
    *Hint: f.seek(offset, 2)*
    """
    print_header("Exercise 18: Seek Reverse")
    # Write your code here
    pass

# =============================================================================
# BONUS CHALLENGES
# =============================================================================

def exercise_19():
    """
    19. CSV to JSON Converter
    Write a script that reads `students.csv` (from Ex 10) and converts it 
    into a JSON file `students.json`.
    """
    print_header("Exercise 19: CSV to JSON")
    # Write your code here
    pass

def exercise_20():
    """
    20. Atomic Write
    Write a function `write_atomic(filename, content)` that writes to a temporary file first, 
    then replaces the target filename (safer against crashes).
    """
    print_header("Exercise 20: Atomic Write")
    # Write your code here
    pass

def exercise_21():
    """
    21. Directory Cleaner
    Write a script that looks into a folder and deletes all `.tmp` files. 
    *Creates dummy .tmp files first to be safe.*
    """
    print_header("Exercise 21: Directory Cleaner")
    # Write your code here
    pass

if __name__ == '__main__':
    # Call exercises here to test
    exercise_1()
    print("\nRun specific examples by calling the functions above!")
