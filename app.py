from Tracker import load_expenses, save_expenses, total_expense, average_expense, total_category_expense, delete_expense, edit_expense
import streamlit as st
import datetime
import pandas as pd
import plotly.express as px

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
            ("Food and Drinks", "Travel", "College", "Friends", "Health", "Fitness", "Entertainment", "Self", "Personal", "फालतू"),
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
categories = ("Food and Drinks", "Travel", "College", "Friends", "Health", "Fitness", "Entertainment", "Self", "Personal",  "फालतू")
if edit_index is not None:
    with st.form("Edit form"):
        st.write("If you want to Edit an Expense, here is the option:")
        selected_expense = expenses[edit_index - 1]
        amount = st.number_input("Amount",value=float(selected_expense["amount"]))
        category = st.selectbox("Which category would you like to choose?", options=categories, index=categories.index(selected_expense["category"]))
        description = st.text_input("Enter description:", placeholder="Please enter description for future", value=selected_expense["description"])
        timestamp = st.date_input("Select Date", value=datetime.datetime.strptime(selected_expense["timestamp"], "%Y-%m-%d, %H:%M:%S").date())
        sub = st.form_submit_button("Edit Expense")


# This updates an expense

    if sub:
        if amount > 0 and category and description.strip():
            edit_expense(
                        expenses,
                        edit_index - 1,
                        amount,
                        category,
                        description.strip(),
                        datetime.datetime.combine(timestamp, datetime.datetime.now().time()).strftime("%Y-%m-%d, %H:%M:%S")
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


def reset_filters():
    st.session_state.selected_category = []
    st.session_state.min_amount = 0.0
    st.session_state.max_amount = 0.0
    st.session_state.start_date = datetime.date(2026, 1, 1)
    st.session_state.end_date = datetime.date.today()
    st.session_state.search_description = ""


with st.container(border=True):

    cl1, cl2, cl3, cl4 = st.columns(4)
    
    # This code block is to filter using category.
    with cl1:
        st.write("Filter by category:")
        display_expenses = pd.DataFrame(expenses)


        display_expenses["timestamp"] = pd.to_datetime(
                display_expenses["timestamp"],
                format="%Y-%m-%d, %H:%M:%S",
                errors="coerce"
                    )
        display_expenses = display_expenses.fillna("—")
        categories = ("Food and Drinks", "Travel", "College", "Friends", "Health", "Fitness", "Entertainment", "Self", "Personal", "फालतू")
        selected_category = st.multiselect("Choose category to filter", categories, key="selected_category")
        if selected_category:
            filtered_expenses = display_expenses[
                display_expenses["category"].isin(selected_category)
            ]
        else:
            filtered_expenses = display_expenses

    # This block is to filter out expenses based on amount range
    with cl2:
        st.write("Filter by amount:")
        min_amount = st.number_input("Minimum amount (₹):", min_value=0.0, step=1.0, format="%.2f", key="min_amount")
        max_amount = st.number_input("Maximum amount (₹):", min_value=0.0, step=1.0, format="%.2f", key="max_amount")

        if min_amount > 0:
            filtered_expenses = filtered_expenses[filtered_expenses["amount"] >= min_amount]
        if max_amount > 0:
            filtered_expenses = filtered_expenses[filtered_expenses["amount"] <= max_amount]

    # This block is to filter out expenses based on date range
    with cl3:
        st.write("Filter by date:")
        start_date = st.date_input("Start Date", value=datetime.date(2026, 1, 1), key="start_date")
        end_date = st.date_input("End Date", value=datetime.date.today(), key="end_date")

        if start_date > end_date:
            st.warning("Start date cannot be later than end date.")
        else:
            start_datetime = datetime.datetime.combine(start_date, datetime.time.min)
            end_datetime = datetime.datetime.combine(end_date, datetime.time.max)

            filtered_expenses = filtered_expenses[
                (filtered_expenses["timestamp"] >= start_datetime) & (filtered_expenses["timestamp"] <= end_datetime)
                    ]
            

    # This is description search block to filter using description
    with cl4:
        search_query = st.text_input("Enter description to search:", placeholder="Search description...", key="search_description")
        filtered_expenses = filtered_expenses[filtered_expenses["description"].str.contains(search_query, case=False, na=False)]
        if filtered_expenses.empty:
            st.info("No expenses found. Try changing your filters.")

    y, x, r, reset_cl, download_cl = st.columns(5)
    
    with reset_cl:
        st.button(
            "🔄 Reset Filters",
            on_click=reset_filters,
            use_container_width=True
                )

    with download_cl:
        download_button = st.download_button(
        label="📥 Download Filtered Expenses",
        data=filtered_expenses.to_csv(index=False).encode("utf-8-sig"),
        file_name="filtered_expenses.csv",
        mime="text/csv",
        use_container_width=True
            )
    st.caption(f"Showing {len(filtered_expenses)} expenses out of {len(expenses)} total expenses.")

# This user-defined function creates a dataframe to display the expenses in a tabular format.
with st.container(border=True):

    st.subheader("📑 Filtered Expenses Table")

    # Create a separate dataframe for selecting expenses
    table_for_selection = filtered_expenses.copy()

    # Add a checkbox column
    table_for_selection.insert(0, "Select", False)

    # Display the table with selectable checkboxes
    edited_table = st.data_editor(
        table_for_selection,
        column_config={
            **column_config,
            "Select": st.column_config.CheckboxColumn(
                "Select",
                help="Select expenses you want to delete",
                default=False
            )
        },
        disabled=[
            column for column in table_for_selection.columns
            if column != "Select"
        ],
        use_container_width=True,
        hide_index=True,
        key="expense_selection_table"
    )

    # Get the original indexes of selected expenses
    selected_indexes = edited_table.index[
        edited_table["Select"]
    ].tolist()

    del_col, info_col = st.columns([1, 3])

    with del_col:
        delete_selected = st.button(
            "🗑️ Delete Selected",
            type="primary",
            disabled=len(selected_indexes) == 0,
            use_container_width=True
        )

    with info_col:
        st.caption("Select one or more expenses from the table above.")

    if delete_selected:
        st.session_state.selected_to_delete = selected_indexes.copy()
        st.session_state.confirm_delete_selected = True

    if st.session_state.get("confirm_delete_selected", False):

        indexes_to_delete = st.session_state.selected_to_delete

        st.warning(
            f"You are about to delete {len(indexes_to_delete)} expenses. "
            "This action cannot be undone."
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            if st.button("Confirm Delete", type="primary"):

                for index in sorted(indexes_to_delete, reverse=True):
                    expenses.pop(index)

                save_expenses(expenses)

                st.session_state.confirm_delete_selected = False
                st.session_state.selected_to_delete = []

                st.session_state.notification = (
                    f"{len(indexes_to_delete)} expense(s) deleted successfully!"
                )

                st.rerun()

        with cancel_col:
            if st.button("Cancel", key="cancel_bulk_delete"):
                st.session_state.confirm_delete_selected = False
                st.session_state.selected_to_delete = []
                st.rerun()

    st.caption(f"{len(selected_indexes)} expenses selected")

    confirm_col, cancel_col = st.columns(2)

    with confirm_col:
        if st.button("Confirm Delete", type="primary", key="confirm_bulk_delete"):
            expenses = [
                expense
                for i, expense in enumerate(expenses)
                if i not in selected_indexes
            ]

            save_expenses(expenses)

            st.session_state.confirm_delete_selected = False
            st.session_state.notification = "Selected expenses deleted successfully!"

            st.rerun()

    with cancel_col:
        if st.button("Cancel", key="cancel_bulk_delete"):
            st.session_state.confirm_delete_selected = False
            st.rerun()

    st.caption(
        f"{len(selected_indexes)} expenses selected"
    )

with st.container(border=True):
    c1, c2 = st.columns(2)
    
with c1:
    with st.container(border=True):
        st.subheader("📈 Monthly Spending Trend")
    with st.container(border=True):
        monthly_total_expenses = filtered_expenses.groupby(filtered_expenses["timestamp"].dt.to_period("M"))["amount"].sum().reset_index()
        monthly_total_expenses["timestamp"] = (monthly_total_expenses["timestamp"].astype(str))
        monthly_total_expenses = monthly_total_expenses.rename(
                                    columns={
                                        "timestamp": "Month",
                                        "amount": "Total Spending (₹)"
                                }
                            )
        if not monthly_total_expenses.empty:
            st.line_chart(monthly_total_expenses, x="Month", y="Total Spending (₹)", use_container_width=True)
        else:
            st.info("No data available for the selected filters to display the monthly spending trend.")
with c2:
    with st.container(border=True):
        st.subheader("📅 Daily Spending Trend")
    with st.container(border=True):
        daily_total_expenses = filtered_expenses.groupby(filtered_expenses["timestamp"].dt.to_period("D"))["amount"].sum().reset_index()
        daily_total_expenses["timestamp"] = (daily_total_expenses["timestamp"].astype(str))
        daily_total_expenses = daily_total_expenses.rename(
                                    columns={
                                        "timestamp": "Day",
                                        "amount": "Total Spending (₹)"
                                    }
                                )
        if not daily_total_expenses.empty:
            st.bar_chart(daily_total_expenses, x="Day", y="Total Spending (₹)", use_container_width=True, width="content")
        else:
            st.info("No data available to display the daily spending trend.")


with st.container(border=True):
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


category_distribution = filtered_expenses.groupby(
    "category"
)["amount"].sum().reset_index()

fig = px.pie(
    category_distribution,
    names="category",
    values="amount",
    title="Spending Distribution by Category",
    hole=0.4
)

fig.update_traces(
    textinfo="percent+label",
    textposition="inside",
    hovertemplate="<b>%{label}</b><br>Amount: ₹%{value:.2f}<br>Share: %{percent}<extra></extra>"
)


with st.container(border=True):
    st.subheader("📊 Spending by Category")
    st.caption("This pie chart shows the distribution of your spending across different categories based on the filtered expenses.")
    with st.container(border=True):
        st.plotly_chart(
            fig,
            use_container_width=True
        )