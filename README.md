# ITCP Project
## Title
 - System Information System
## Made by
 - Uriel Laurence M. Mendoza
## About
 - The Student Information System is a Text-Based (Formerly Tkinter) System.
 - The system was originally a Tkinter Desktop Application, however I downgraded it to text-based, so my partner and I wouldn't have a difficult time debugging the system.
## Core Functionalities
### 1. Add New Student Record (Create)
 - The user is prompted to enter the Name, Course, and Year.
 - The program automatically generates a unique Student ID (e.g., by finding the highest existing ID and incrementing it).
 - The new record is formatted and appended as a new line to the students.txt file.
### 2. View All Student Records (Read)
 - The program reads the entire students.txt file line by line.
 - Each line (record) is parsed, and the fields are displayed in a clean, tabulated format in the console.
### 3. Update Student Record
The user is prompted to enter the Student ID of the record they wish to modify.
The program reads all records into memory.
It searches for the matching ID.
If found, the user is prompted to enter the new value for a specific field (e.g., "Enter new Course:").
The program modifies the record in memory.
The entire updated list of records is then written back to the students.txt file, overwriting the original content.
### 4. Delete Student Record
 - The user is prompted to enter the Student ID of the record they wish to delete.
 - The program reads all records into memory.
 - It searches for the matching ID.
 - If found, the record is removed from the list in memory.
 - The entire remaining list of records is then written back to the students.txt file, effectively removing the deleted record.
