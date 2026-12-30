from Tracker import load_expenses, save_expenses, total_expense, average_expense, total_category_expense, delete_expense, edit_expense
import streamlit as st
import datetime
import pandas as pd

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

expenses = load_expenses()
total = total_expense(expenses)
average = average_expense(expenses)

# Creates a heading for the application and a welcome message.
col1, col2 = st.columns([3, 1])

with col1:
    st.title("💰 Expense Tracker")
    st.caption("Your personal finance dashboard")
    if "notification" in st.session_state:
        st.toast(st.session_state.notification)
        del st.session_state.notification

with col2:
    st.write("")
    st.success("● Dashboard Active")


# This is section to Add an Expense

st.subheader("Add an expense")
with st.container(border=True):

    if "expense_amount" not in st.session_state:
        st.session_state.expense_amount = 0.0

    if st.session_state.get("reset_add_form", False):
        st.session_state.expense_amount = 0.0
        st.session_state.expense_category = None
        st.session_state.expense_description = ""
        st.session_state.reset_add_form = False

    amount = st.number_input(
        "Enter amount (₹):",
        min_value=0.0,
        step=1.0,
        format="%.2f",
        key="expense_amount"
    )

    def adjust_amount(change):
        st.session_state.expense_amount = max(
            0.0,
            st.session_state.expense_amount + change
        )
    adjustments = [-100, -10, -1, 1, 10, 100]

    cols = st.columns(6)

    for col, change in zip(cols, adjustments):
        with col:
            st.button(
                f"{change:+}",
                on_click=adjust_amount,
                args=(change,),
                width="stretch")
            
    with st.form("expense_form"):
        amount = st.session_state.expense_amount
        category = st.selectbox(
            "Which category will you like to choose?",
            ("Food", "Travel", "College", "Friends", "Self", "Personal", "फालतू"),
            index=None,
            placeholder="Select category...",
            key="expense_category")
        description = st.text_input(
            "Enter description:",
            placeholder="Please enter description that you will understand",
            key="expense_description")
        submitted = st.form_submit_button("Add Expense")


# This adds the expenses

if submitted:
    if amount > 0 and category and description:
        expense = {"amount": amount, "category": category, "description": description,"timestamp": datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")}
        expenses.append(expense)
        save_expenses(expenses)
        st.session_state.notification = "Expense added successfully!"
        st.session_state.reset_add_form = True
        st.rerun()
    else:
        st.error("Please fill all fields correctly.")


# This is section to delete an Expense
if st.session_state.get("reset_delete_form", False):
    st.session_state.delete_index = None
    st.session_state.reset_delete_form = False
st.subheader("Delete a expense")
with st.form("Deletion from"):
    st.write("If you want to Delete an Expense, here is the option:")
    delete = st.selectbox(
                "Select Expense to delete:",
                options=range(1, len(expenses) + 1),
                index=None,
                format_func=lambda i: (
                            f"{expenses[i-1]['category']} -- "
                            f"{expenses[i-1]['description'].strip()} -- "
                            f"₹{expenses[i-1]['amount']:.2f}"
                                ),
                placeholder="Select an Index",
                key="delete_index"
                    )
    submit = st.form_submit_button("Delete Expense")
    @st.dialog("Confirm Deletion")
    def confirm_deletion(delete):

        selected_expense = expenses[delete - 1]

        st.warning("Are you sure you want to delete this expense?")

        st.write(f"**Category:** {selected_expense['category']}")
        st.write(f"**Description:** {selected_expense['description']}")
        st.write(f"**Amount:** ₹{selected_expense['amount']:.2f}")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Cancel", width="stretch"):
                st.rerun()

        with col2:
            if st.button(
                "Confirm Delete",
                type="primary",
                width="stretch"
            ):
                delete_expense(delete, expenses)
                save_expenses(expenses)

                st.session_state.notification = "Expense deleted successfully!"
                st.session_state.reset_delete_form = True

                st.rerun()


# This deletes an expense

if submit:
    if delete is not None:
        confirm_deletion(delete)
    else:
        st.error("Please select an expense.")




# This is section to edit an Expense
if st.session_state.get("reset_edit_form", False):
    st.session_state.edit_index = None
    st.session_state.reset_edit_form = False
st.subheader("Edit an Expense")
edit_index = st.selectbox(
    "Select Expense to Edit:",
    options=range(1, len(expenses) + 1),
    format_func=lambda i: (
                f"{expenses[i-1]['category']} -- "
                f"{expenses[i-1]['description'].strip()} -- "
                f"₹{expenses[i-1]['amount']:.2f}"
                    ),
    index=None,
    placeholder="Select an Expense",
    key="edit_index"
    )
categories = ("Food", "Travel", "College", "Friends", "Self", "Personal",  "फालतू")
if edit_index is not None:
    with st.form("Edit form"):
        st.write("If you want to Edit an Expense, here is the option:")
        selected_expense = expenses[edit_index - 1]
        amount = st.number_input("Amount",value=float(selected_expense["amount"]))
        category = st.selectbox("Which category would you like to choose?", options=categories, index=categories.index(selected_expense["category"]))
        description = st.text_input("Enter description:", placeholder="Please enter description for future", value=selected_expense["description"])
        sub = st.form_submit_button("Edit Expense")

# This updates an expense

    if sub:
        if amount > 0 and category and description.strip():
            edit_expense(
                            expenses,
                            edit_index - 1,
                            amount,
                            category,
                            description.strip()
                            )

            save_expenses(expenses)

            st.session_state.notification = "Expense updated successfully!"
            st.session_state.reset_edit_form = True
            st.rerun()
        else:
            st.error("Please fill all fields correctly.")

# This user-defined function creates a dataframe to display the expenses in a tabular format.
column_config = {
    "amount": st.column_config.NumberColumn("amount", format="₹%.2f",
        width="small"),
    "category": st.column_config.Column("category", width="small"),
    "description": st.column_config.Column("description", width="medium"),
    "timestamp": st.column_config.Column("timestamp", width="medium"),
    "updated_at": st.column_config.Column("updated_at", width="medium")
}
st.subheader("Expense Table")
display_expenses = pd.DataFrame(expenses)
display_expenses = display_expenses.fillna("—")
categories = ("Food", "Travel", "College", "Friends", "Self", "Personal", "फालतू")
selected_category = st.multiselect("Choose category to filter", categories)
if selected_category:
    filtered_expenses = display_expenses[
        display_expenses["category"].isin(selected_expense)
    ]
else:
    filtered_expenses = display_expenses

st.text_input("Enter description to search:", placeholder="This is case-sensitive")
description_in_data = expenses["description"]

# time=  expenses("timestamp")
# timestamp = st.multiselect("Choose Time to filter", time)

# This user-defined function creates a dataframe to display the expenses in a tabular format.
st.dataframe(
    filtered_expenses,
    column_config=column_config,
    use_container_width=True,
    hide_index=True
)

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric(
            label="💰 Total Expenditure",
            value=f"₹{total:,.2f}"
        )

with col2:
    with st.container(border=True):
        st.metric(
            label="📊 Total Transactions",
            value=len(expenses)
        )

with col3:
    with st.container(border=True):
        st.metric(
            label="📈 Average Expense",
            value=f"₹{average:,.2f}"
        )



# This user-defined function creates a bar chart to visualize the total expenses by category.

category_totals = total_category_expense(expenses)
category_df = pd.DataFrame(
    category_totals.items(),
    columns=["Category", "Amount"]
)
st.subheader("📊 Spending by Category")

st.bar_chart(total_category_expense(expenses))