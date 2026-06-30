# Payroll Management System

A **Python-based Payroll Management System** that automates employee management, attendance tracking, payroll processing, and salary report generation using **MySQL** as the backend database. The project is designed to reduce manual payroll work by providing an efficient and organized system for managing employee records and salary calculations.

---

## 📌 Features

- 👨‍💼 Employee Management
  - Add new employees
  - Remove employees
  - Update employee records
  - View employee information

- 🕒 Attendance Management
  - Employee check-in and check-out
  - Automatic attendance recording
  - Full-day and half-day attendance calculation

- 💰 Payroll Processing
  - Automatic salary calculation
  - Attendance-based salary generation
  - Allowance calculation
  - Deduction calculation
  - Net salary computation

- 📄 Reports
  - Generate salary sheet
  - Export salary details to CSV

- 🔐 Security
  - Management password authentication
  - Employee password verification

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Logic |
| MySQL | Database Management |
| mysql-connector-python | Python-MySQL Connectivity |
| CSV Module | Salary Report Generation |
| datetime Module | Date & Time Handling |
| random Module | Password Generation |

---

## 📂 Project Structure

```
Payroll-Management-System/
│
├── projectpayroll.py        # Main application
├── salary.csv               # Generated salary reports
├── README.md
└── Database (MySQL)
    ├── employee
    ├── attendance
    ├── tempattendance
    ├── salary
    ├── allowance
    ├── deduction
    └── passwd
```

---

## ⚙️ Database Tables

The project uses the following MySQL tables:

- employee
- attendance
- tempattendance
- salary
- allowance
- deduction
- passwd

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Payroll-Management-System.git
```

### 2. Navigate to Project

```bash
cd Payroll-Management-System
```

### 3. Install Dependencies

```bash
pip install mysql-connector-python
```

### 4. Create MySQL Database

Create a database named:

```sql
payroll_system
```

Create all required tables inside the database.

Update the MySQL credentials inside the Python file if necessary:

```python
host="localhost"
user="root"
password="your_password"
database="payroll_system"
```

---

## ▶️ Running the Project

Run the application using:

```bash
python projectpayroll.py
```

---

## 📋 Main Menu

```
1. Make Salary Sheet
2. Check Employee Data
3. Add Employee
4. Remove Employee
5. Update Employee Record
6. Check Attendance List
7. Exit
```

---

## 📊 How Salary is Calculated

The salary is calculated based on:

- Monthly base salary
- Employee attendance
- Allowances
- Deductions
- Minimum attendance requirement

Formula:

```
Net Salary =
(Attendance Salary)
+ Total Allowances
- Total Deductions
```

Employees with attendance below the minimum required threshold receive no salary for that payroll cycle.

---

## 🔒 Authentication

Management operations require a management password.

Employee details can only be viewed after successful employee password verification.

---

## 📷 Screenshots

You can add screenshots here after uploading them.

Example:

```
screenshots/
├── menu.png
├── attendance.png
├── salary.png
```

---

## 🎯 Project Objectives

- Automate payroll management.
- Reduce manual salary calculation.
- Maintain employee records efficiently.
- Record employee attendance accurately.
- Generate payroll reports automatically.
- Improve payroll accuracy using database integration.

---

## 🔮 Future Improvements

- Graphical User Interface (Tkinter/PyQt)
- Web Version (Flask/Django)
- Biometric Attendance Integration
- Email Salary Slips
- PDF Payslip Generation
- Role-Based Access Control
- Employee Dashboard
- Monthly Analytics
- Backup and Restore Database
- Cloud Database Support

---

## 👨‍💻 Author

**Novesh Kumar**

Cybersecurity & Python Enthusiast

---

## 📄 License

This project is developed for educational and learning purposes.

Feel free to fork, modify, and improve the project.
