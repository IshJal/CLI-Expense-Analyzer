# Expense Analyzer

## Video demo

https://www.youtube.com/watch?v=dQpi7ihV-nE

---

## Description
Welcome to Expense Analyzer! This a command line application written in Python, designed to help users to track and analyse personal expenses stored in a CSV file. This ```README``` provides a comprehensive guide to understand , set up and utilize this project effectively. The project was developed as the final project for CS50's Introduction to Programming with Python(CS50P).


## 1. Overview

The Expense Analyzer is an interactive CLI appliction developed using Python. It allows user to cerate a CSV file to add expenses. Based on the recorded expenses it provides user with analysis of expenses by category, identify highest recorded expense, calculate total of expenses and generate monthly summaries. It demonstrate file handling,modular design, data processing,automated testing with ```pytest```, and error handling.


## 2. Project Structure
```
expense_analyzer/
│
├── project.py       # Main application code
├── test_project.py  # Pytest unit tests
├── requirement.txt  # External dependencies
└── README.md.       # Project documentation
```

## 3. Features

- Display a stylized "Expense Analyzer" title using randomly selected ASCII fonts
- Create a CSV expense file named as the user input or load an existing CSV expense file
- The user is given a menu with a set of choices for analysing expenses
- Operation 1 : Add new expense records to the CSV file. Each record should have the following format - date, category, amount, description
- Operation 2: Calculate total expenses
- Operation 3: View expenses grouped by category
- Operation 4: Identify the highest expense or expenses (if there are multiple records of same amount)
- Operation 5: Generate a monthly expense summary, with an option to filter based on month (```YYYY-MM```)
- Operation 6: User can exit the Expense Analyser
- Robust error handling for invalid input and missing files
- Fully testable core logic using ```pytest```


## 4. Installation and Setup
1. Clone or download the project
    ```
    git clone <repository-url>
    cd project
    ```
2. Install required dependencies
    ```
    pip install -r requirements.txt
    ```


## 5. How to Run the program
Run the main application using:
    ```
    python project.py
    ```
<br>You will be prompted to:<br>
1. Enter a CSV file name (a new CSV file or exisitng CSV file)
2. The program will prompt you to select an operation from a menu
3. Add a new expense or view analytics as required
4. You can exit the program with Exit (operation no 6)


## 6. Running Tests

The project includes automated tests written with pytest<br>
Run the test application using:<br>
    ```
        pytest test_project.py
    ```
<br>The test validates the core analysis logic:<br>
1. File handling behavior
2. Calculating total of expenses
3. Calculating category based expenses
4. Calculating highest expense/expenses
5. Calculating monthly summary of expenses
6. Error handling for missing or invalid data


## 7. Dependencies
The project use following external libraries:<br>
 ```pyfiglet``` - for rendering ASCII art titles<br>
```tabulate``` - for displaying menu and data in formatted tables<br>
These are listed in ```requirement.txt```


## 8. Design
- CSV files are used for portability and simplicity.
- Input validation and exception handling are used throughout to ensure robustness.
- To make the program strong for testing, core logic calcultaions and data processing is seperated from user interaction.
- Functions return values where possible, instead of printing directly.


## 9. Final Notes
The project Expense Analyser reflects concepts learned throughout CS50P, including:
- File I/O
- Dictionaries and Lists
- Exception handling
- Modular programming
- Automated testing

## 10. Author
Ishanthi Jalthotage.<br> Final Project for CS50P Introduction to Programming with Python.
