# Bank Account Class (OOP Practice)

A robust, object-oriented Python application that simulates an automated bank account tracking system. This project was built to master the foundational mechanics of state management and class design.

## 🛠️ Features Implemented
* **Encapsulated State Tracking:** Uses instance variables (`self`) to securely bind user names and account balances to individual objects.
* **Input & Transaction Validation:** Employs explicit conditional logic to intercept overdraft attempts, halting operations via `raise ValueError` to prevent data corruption.
* **Custom String Formatting:** Overrides the native `__str__` dunder method to output clean, human-readable account statements incorporating currency symbols.
* **Default Argument Initialization:** Dynamically assigns an opening balance of ₹0 if no starting capital is explicitly provided.

## 💻 Tech Stack & Concepts
* **Language:** Python 3.12
* **Paradigms:** Object-Oriented Programming (OOP), Exception Handling, String Formatting (f-strings)

## 🚀 How to Run Locally
Ensure you have Python installed, then run the script using your terminal:
```bash
python bank_acc_class.py