# 🏦 Banking Management System Using Python

## 📌 About the Project

The **Banking Management System** is a simple Python-based console application that allows users to manage their bank accounts. It provides basic banking operations such as creating an account, depositing money, withdrawing money, viewing account details, updating personal information, and deleting an account.

This project uses **JSON file handling** to store and manage account information permanently. It also uses Python's built-in modules to generate unique account numbers.

The main purpose of this project is to understand and practice Python concepts such as Object-Oriented Programming (OOP), file handling, exception handling, JSON, and built-in modules.

## ✨ Features

- **Create Account:** Create a new bank account by providing your name, age, email, and PIN.
- **Deposit Money:** Deposit money into an existing bank account.
- **Withdraw Money:** Withdraw money from your account if sufficient balance is available.
- **View Account Details:** Display your personal and banking information.
- **Update Account Details:** Update your name, email, and PIN.
- **Delete Account:** Permanently delete an existing bank account after confirmation.
- **Automatic Account Number Generation:** Generate a random account number using letters, numbers, and special characters.
- **JSON Data Storage:** Store account information in a JSON file for future use.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **JSON** – To store and retrieve account information.
- **Random Module** – To generate random account numbers.
- **String Module** – To generate letters, digits, and special characters.
- **Pathlib Module** – To check file existence and manage file paths.

## 📂 Project Structure

```text
Banking-Management-System/
│
├── main.py
├── data.json
└── README.md
```

**File Description:**

- `main.py` – Contains the main banking system implementation.
- `data.json` – Stores the account information.
- `README.md` – Provides project documentation.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/milanadhikari-np/Bank-Management.git
```

### 2. Navigate to the Project Directory

```bash
cd Banking-Management-System
```

### 3. Run the Program

```bash
python main.py
```

**Note:** Python 3 must be installed on your computer. No external libraries are required because this project uses Python's built-in modules.

## 🚀 How to Use

After running the program, a menu will appear:

```text
Press 1 for Creating an Account
Press 2 for Depositing money in your Account
Press 3 for Withdrawing money
Press 4 for your Details
Press 5 for Updating your Details
Press 6 for Deleting your Account

Tell your response:
```

Enter the corresponding number to perform the desired banking operation.

## 📚 Python Concepts Practiced

Through this project, I practiced the following Python concepts:

- Classes and Objects
- Object-Oriented Programming (OOP)
- Class Methods and Encapsulation
- File Handling
- JSON Serialization and Deserialization
- Exception Handling (try-except)
- List Comprehension
- Conditional Statements
- Random Number Generation
- Python Built-in Modules

## 🔮 Future Improvements

Some improvements that can be implemented in the future:

- Add a graphical user interface (GUI).
- Implement transaction history.
- Add stronger PIN validation and password protection.
- Implement money transfer between accounts.
- Add better input validation and error handling.
- Introduce database integration using MySQL or SQLite.
- Improve account number generation and security.

## ⚠️ Disclaimer

This project is developed for educational and learning purposes only. It is not intended for real-world banking operations. The current implementation stores sensitive information, including PINs, in a JSON file without encryption, so it should not be used to manage real money or personal banking information.

## 👨‍💻 Author

**Milan Adhikari**

Computer Engineering Student

---

⭐ If you find this project useful, feel free to explore the code and suggest improvements!
