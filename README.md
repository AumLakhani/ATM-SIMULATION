# 🏧 ATM Simulator using Python

A console-based **ATM Simulation System** developed using Python that replicates basic ATM banking operations. It allows users to access their accounts using a unique ID, authenticate using an ATM PIN, and perform banking transactions through an interactive, menu-driven interface.

## 🚀 Features

- **Unique ID Authentication:** Identifies customers using their unique account ID.
- **Customer Identification:** Displays the account holder's name and account type.
- **PIN Verification:** Authenticates users before performing banking operations.
- **Balance Inquiry:** Checks the available account balance.
- **Cash Withdrawal:** Withdraws money with balance validation.
- **Cash Deposit:** Deposits money and updates the account balance.
- **PIN Management:** Allows users to securely change their ATM PIN after verification.
- **Account Information:** Displays basic customer account details.
- **Input Validation:** Handles invalid choices, incorrect PINs, and invalid transaction amounts.
- **Session Management:** Provides menu navigation and an option to exit the ATM session.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Concepts:** Dictionaries, Nested Dictionaries, Functions, Loops, Conditional Statements, Exception Handling, and User Input Validation.

## 📂 Project Structure

```text
ATM-Simulator/
│
├── atm.py
└── README.md
```

## ⚙️ How to Run

**1. Clone the repository**

```bash
git clone <https://github.com/AumLakhani/ATM-SIMULATION.git/>
```

**2. Navigate to the project directory**

```bash
cd ATM-SIMULATION
```

**3. Run the Python application**

```bash
python atm-simulation.py
```

## 🔄 Application Workflow

1. Start the ATM Simulator.
2. Enter your unique account ID.
3. The system searches for the matching account.
4. Upon successful identification, the customer's name and account type are displayed.
5. Access the main menu.
6. Select a banking operation or change PIN.
7. Enter the ATM PIN for authentication.
8. Complete the selected operation.
9. Return to the main menu or exit the session.

## 🏦 Available Banking Operations

| Option | Operation | Description |
|---|---|---|
| 1 | Check Balance | Displays the available account balance. |
| 2 | Withdraw Money | Deducts the requested amount from the balance. |
| 3 | Deposit Money | Adds the deposited amount to the balance. |
| 4 | Change PIN | Updates the ATM PIN after verification. |
| 5 | Account Information | Displays customer account details. |

## 🧠 Key Learning Outcomes

Through this project, I explored:

- Managing multiple customer records using nested dictionaries.
- Searching and retrieving specific account information.
- Implementing PIN-based authentication.
- Performing banking transactions and updating account balances.
- Organizing programs using modular functions.
- Applying loops and conditional statements for menu navigation.
- Handling invalid inputs using exception handling.

## ⚠️ Limitations

- Account information is currently stored in Python dictionaries.
- Changes to balances and PINs are not permanently saved after program termination.
- This project is an educational simulation and is not intended for real banking transactions.
- PINs are stored in plain text in the demonstration dataset.

## 🔮 Future Improvements

- Implement permanent data storage using JSON or SQLite.
- Add transaction history and digital receipts.
- Introduce daily withdrawal limits.
- Implement account locking after repeated incorrect PIN attempts.
- Add an admin panel for account management.
- Develop a graphical user interface (GUI).

## 👨‍💻 Author

**Aum Lakhani**

Diploma in Information Technology

**Project:** Python ATM Simulator

---

⭐ If you find this project useful, consider giving the repository a star!
