# Expense Tracker 💰

A personal expense tracking application built with Python and Streamlit to record, manage, and analyze daily expenses.

This project started as a command-line application and is now evolving into an interactive financial dashboard.

## ✨ Features

- Add new expenses.
- Edit existing expenses.
- Delete expenses.
- View expense history.
- Automatically record transaction date and time.
- Track when an expense was last updated.
- Persistent storage using JSON.
- Interactive Streamlit dashboard.
- Total expenditure metric.
- Total transactions metric.
- Average expense metric.
- Category-wise expense analysis.
- Customizable dashboard theme.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive web interface |
| Pandas | Data processing and display |
| JSON | Local data storage |
| Git | Version control |
| GitHub | Repository hosting |

## 📂 Project Structure

```text
Expense_Tracker/
│
├── main.py             # Command-line application
├── app.py              # Streamlit dashboard
├── tracker.py          # Expense management functions
├── Expenses.json       # Expense data storage
├── .streamlit/
│   └── config.toml     # Dashboard theme configuration
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MightyGranny/Expense_Tracker.git
cd Expense_Tracker
```

### 2. Install dependencies

```bash
pip install streamlit pandas
```

### 3. Run the Streamlit dashboard

```bash
streamlit run app.py
```

### 4. Run the command-line version

```bash
python main.py
```

## 📊 Dashboard Overview

The dashboard provides an easy way to understand personal spending through:

- **Total Expenditure:** Total money spent.
- **Total Transactions:** Number of recorded expenses.
- **Average Expense:** Average amount spent per transaction.
- **Category Analysis:** Spending distribution across categories.
- **Expense History:** Detailed records of previous expenses.

## 💾 Data Storage

The application uses a JSON file to store expense records locally. This allows expenses to remain saved between application sessions without requiring an external database.

## 🔮 Future Improvements

- Monthly expense reports.
- Advanced expense filtering.
- Search functionality.
- Budget management.
- Interactive charts.
- CSV export.
- Database integration.
- Cloud deployment.

## 👨‍💻 Author

**MightyGranny**

[GitHub Profile](https://github.com/MightyGranny)

---

⭐ If you find this project useful, consider giving it a star!
