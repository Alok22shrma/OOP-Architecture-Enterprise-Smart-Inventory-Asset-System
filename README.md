
# Enterprise Smart Inventory & Asset Management System

## 1. Project Overview

This project is a Python-based Inventory and Asset Management
System developed using Object-Oriented Programming (OOP).

It manages different types of library items such as Books,
Magazines, and Digital Media.

The project demonstrates important OOP concepts including
Inheritance, Encapsulation, Polymorphism, and Abstraction.

## 2. Objectives

- To manage inventory items efficiently.
- To add and display different inventory items.
- To manage item checkout and return.
- To calculate fees for returned items.
- To maintain inventory activity records.
- To implement advanced Python OOP concepts.

## 3. Technologies Used

- Programming Language: Python 3
- Concepts: Object-Oriented Programming
- Module: abc (Abstract Base Class)
- IDE: Visual Studio Code

## 4. Project Structure

Project_5/
|
|-- models.py
|-- inventory.py
|-- main.py
|-- README.md

## 5. OOP Concepts Implemented

### Abstraction
Used ABC and abstractmethod to create the LibraryItem
abstract base class.

### Inheritance
Book, Magazine, and DigitalMedia inherit from LibraryItem.

### Encapsulation
Private attributes __price and __borrowed protect
important object data.

### Polymorphism
Each child class implements its own calculate_fee()
and display_metadata() methods.

### Magic Methods
The project implements:
- __str__()
- __len__()
- __repr__()
- __eq__()

### Property Decorators
@property and @setter are used for controlled
access to private attributes.

## 6. Main Features

1. Add new books.
2. Display inventory.
3. Checkout inventory items.
4. Return borrowed items.
5. Calculate return fees.
6. Display inventory summary.
7. Generate audit reports.

## 7. Fee Calculation

- Book: Rs. 2 per day
- Magazine: Rs. 1 per day
- Digital Media: Rs. 0.50 per day

## 8. Installation and Execution

Step 1: Install Python 3.

Step 2: Open the project folder in VS Code.

Step 3: Open the terminal.

Step 4: Run the following command:

python main.py

No external packages are required.

## 9. Expected Output

The application displays a menu containing:

1. Display Inventory
2. Add Book
3. Checkout Item
4. Return Item
5. Inventory Summary
6. Audit Report
0. Exit

## 10. Conclusion

The Enterprise Smart Inventory and Asset Management
System demonstrates how Python OOP concepts can be
used to develop a structured inventory application.

It provides practical experience with classes, objects,
inheritance, encapsulation, abstraction, polymorphism,
and magic methods.
