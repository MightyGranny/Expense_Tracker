from Tracker import load_expenses, save_expenses, add_expense, display_expenses, edit_expense, delete_expense
import streamlit as st
import datetime

expenses = load_expenses()

try:
    with open("Expenses.json", "r") as f:
        expenses = st.jsonson.load(f)
except FileNotFoundError:
    expenses = []
    print("Starting with an empty expense list.")
st.title("Expense Tracker")
st.write("Welcome to the Expense Tracker!")
with st.form("expense_form"):
        amount = st.number_input("Enter amount: ")
        category = st.text_input("Enter category: ")
        description = st.text_input("Enter description: ")
        submitted = st.form_submit_button("Add Expense")

if submitted:
    if amount > 0 and category and description:
        expense = {"amount": amount, "category": category, "description": description,"timestamp": datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")}
        expenses.append(expense)
        st.success("Expense added successfully!")
    else:
        st.error("Please fill all fields correctly.")