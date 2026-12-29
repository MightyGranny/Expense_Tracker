from Tracker import load_expenses, save_expenses, total_expense, average_expense, total_category_expense, delete_expense
import streamlit as st
import datetime
import pandas as pd

expenses = load_expenses()


# Creates a heading for the application and a welcome message.

st.title("Expense Tracker")
st.write("Welcome to the Expense Tracker!")


# This is section to Add an Expense

st.subheader("Add an expense")
with st.form("expense_form"):
        amount = st.number_input("Enter amount:", placeholder="Enter correct amount")
        category = st.selectbox("Which category will you like to choose?", ("Food", "Travel", "College", "Friends", "Self", "Personal"), index=None, placeholder="Select category...")
        description = st.text_input("Enter description: ")
        submitted = st.form_submit_button("Add Expense")


# This adds the expenses

if submitted:
    if amount > 0 and category and description:
        expense = {"amount": amount, "category": category, "description": description,"timestamp": datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")}
        expenses.append(expense)
        save_expenses(expenses)
        st.success("Expense added successfully!")
    else:
        st.error("Please fill all fields correctly.")


# This is section to delete an Expense

st.subheader("Delete a expense")
with st.form("Deletion from"):
    st.write("If you want to Delete an Expense, here is the option:")
    delete = st.selectbox("Select Expense to delete:", index=None, options=range(1, len(expenses)+1), placeholder="Select an Index")
    submit = st.form_submit_button("Delete Expense")


# This deletes an expense

if submit:
    if delete != None:
        delete_expense(delete, expenses)
        st.success("Expense successfully deleted!")
        save_expenses(expenses)
    else:
        st.error("Please fill all fields correctly.")

# This user-defined function creates a dataframe to display the expenses in a tabular format.

column_config = {
    "amount": st.column_config.NumberColumn("amount", format="₹%.2f"),
    "category": st.column_config.Column("category"),
    "description": st.column_config.Column("description"),
    "timestamp": st.column_config.Column("timestamp"),
    "updated_at": st.column_config.Column("updated_at")
}


# This user-defined function creates a dataframe to display the expenses in a tabular format.

st.dataframe(expenses, column_config=column_config)
col1, col2, col3 = st.columns(3)
col1.metric("Total Expenditure", f"₹{total_expense(expenses)}")
col2.metric("Total Transactions", f"{len(expenses)}")
col3.metric("Average Expense", f"₹{average_expense(expenses)}")




# This user-defined function creates a bar chart to visualize the total expenses by category.

category_totals = total_category_expense(expenses)
category_df = pd.DataFrame(
    category_totals.items(),
    columns=["Category", "Amount"]
)

st.bar_chart(category_df, x="Category", y="Amount")