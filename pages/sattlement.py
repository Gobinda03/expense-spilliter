import streamlit as st
from utils.database import get_all_expenses, get_members
from utils.calculation import (
    calculate_balances,
    simplify_settlements
)


st.title("💸 Settlement Summary")


# Check Group
if 'group_id' not in st.session_state:
    st.warning("Please select a group first")
    st.stop()

group_id = st.session_state['group_id']
members = get_members(group_id)


expenses = get_all_expenses(group_id)

if expenses:
    total, share, balances = calculate_balances(
        expenses,
        members
    )

    st.subheader("Overall Summary")

    st.write(f"Total Expense: ₹{total:.2f}")
    st.write(f"Equal Share Per Person: ₹{share:.2f}")

    st.subheader("Balances")

    for person, balance in balances.items():
        if balance > 0:
            st.success(f"{person} should receive ₹{balance:.2f}")
        elif balance < 0:
            st.error(f"{person} should pay ₹{-balance:.2f}")
        else:
            st.info(f"{person} is settled")

    st.subheader("Optimized Settlements")
    settlements = simplify_settlements(balances)

    for settlement in settlements:
        st.write(settlement)

else:
    st.warning("No expenses available")
