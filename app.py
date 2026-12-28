from Tracker import load_expenses, save_expenses, total_expense, average_expense, total_category_expense 
import streamlit as st
import datetime

expenses = load_expenses()


st.title("Expense Tracker")
st.write("Welcome to the Expense Tracker!")
with st.form("expense_form"):
        amount = st.number_input("Enter amount: ")
        category = st.text_input("Enter category: ")
        description = st.text_input("Enter description: ")
        submitted = st.form_submit_button("Add Expense")
column_config = {
    "amount": st.column_config.NumberColumn("amount", format="₹%.2f"),
    "category": st.column_config.Column("category"),
    "description": st.column_config.Column("description"),
    "timestamp": st.column_config.Column("timestamp"),
    "updated_at": st.column_config.Column("updated_at")
}
st.dataframe(expenses, column_config=column_config)
col1, col2, col3 = st.columns(3)
col1.metric("Total Expenditure", f"₹{total_expense(expenses)}")
col2.metric("Total Transactions", f"{len(expenses)}")
col3.metric("Average Expense", f"₹{average_expense(expenses)}")
result = total_category_expense(expenses)
print(type(result))
if submitted:
    if amount > 0 and category and description:
        expense = {"amount": amount, "category": category, "description": description,"timestamp": datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")}
        expenses.append(expense)
        save_expenses(expenses)
        st.success("Expense added successfully!")
    else:
        st.error("Please fill all fields correctly.")