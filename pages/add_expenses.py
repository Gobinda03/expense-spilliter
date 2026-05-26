import streamlit as st
from utils.database import add_expense, get_members, get_groups
from datetime import date

st.title("Add Expenses")

# groups = get_groups()
# if not groups:
#     st.warning("No groups available")
#     st.stop()
# group_options = {
#     group[1]: group[0]
#     for group in groups
# }
# selected_group = st.selectbox(
#     "Choose Group",
#     list(group_options.keys())
# )
# group_id = group_options[selected_group]

# Check Group
if 'group_id' not in st.session_state:
    st.warning("Please select a group first")
    st.stop()

group_id = st.session_state['group_id']
members = get_members(group_id)

# Form
with st.form("expense_form"):
    title = st.text_input("Expense Title")

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=1.0
    )

    paid_by = st.selectbox(
        "Paid By",
        members
    )

    category = st.selectbox(
        "Category",
        ["Vegitables", "Grocessaries", "Water", "Utilities", "Other"]
    )

    expense_date = st.date_input(
        "Expense Date",
        value=date.today()
    )

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        add_expense(
            group_id,
            title,
            amount,
            paid_by,
            category,
            str(expense_date)
        )
        st.success("Expense Added Successfully")