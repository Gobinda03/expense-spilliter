import streamlit as st
import pandas as pd
from utils.database import get_all_expenses

st.title("All Expenses")

# Check group
if 'group_id' not in st.session_state:
    st.warning("Please Select Group First")
    st.stop()

group_id = st.session_state['group_id']


# view expenses
expenses = get_all_expenses(group_id)

if expenses:
    
    columns = [
        "ID",
        "Group ID",
        "Title",
        "Amount",
        "Paid By",
        "Category",
        "Date"
    ]

    df = pd.DataFrame(expenses, columns=columns)
    df = df.drop(columns=["ID", "Group ID"])
    st.dataframe(df, use_container_width=True)
else:
    st.info("No enpenses added yet")