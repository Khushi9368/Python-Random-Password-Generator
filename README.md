# Secure Random Password Generator (Python)

A lightweight, interactive command-line application built in core *Python* that generates strong, randomized passwords and allows users to save labeled credentials locally.

## Features
- *Custom Password Length:* Prompts the user for desired length and enforces a minimum 8-character security rule.
- *High Complexity:* Combines uppercase and lowercase letters, digits, and special punctuation characters using Python's string and random modules.
- *Input Validation:* Handles non-numeric user inputs gracefully using try-except error handling.
- *Local Credential Storage:* Optionally saves generated passwords with account labels into a local saved_passwords.txt file.

## Technologies & Concepts Used
- *Language:* Python 3
- *Built-in Modules:* random, string
- *Core Concepts:* Functions, List Comprehensions, Conditional Logic, Exception Handling (try-except), and File I/O (with open).

## How to Run
1. Clone or download this repository to your local machine.
2. Open a terminal/command prompt in the project folder.
3. Run the script:
   bash
   python password_generator.py
   

## Sample Output
text
--- Secure Random Password Generator ---
Enter desired password length (minimum 8): 12
Your random password is: k9#mP2\$vL8@x
Do you want to save this password to a file? (y/n): y
Enter account/app name for this password (e.g., Gmail): Gmail
Password saved successfully in 'saved_passwords.txt'!
