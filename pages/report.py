import streamlit as st
import pandas as pd
from collections import defaultdict

from utils.database import (
    get_groups,
    get_members,
    get_group_summary
)

st.title("📊 Expense Report Dashboard")

# ---------------- GROUP SELECT ---------------- #

groups = get_groups()

if not groups:
    st.warning("No groups available")
    st.stop()

group_options = {g[1]: g[0] for g in groups}

selected_group = st.selectbox(
    "Choose Group",
    list(group_options.keys())
)

group_id = group_options[selected_group]

members = get_members(group_id)
expenses = get_group_summary(group_id)

# ---------------- CALCULATIONS ---------------- #

if expenses:

    total_expense = sum([e[0] for e in expenses])

    no_of_members = len(members)

    per_head = total_expense / no_of_members

    paid_map = defaultdict(float)

    for amount, paid_by in expenses:
        paid_map[paid_by] += amount

    balances = {}

    for m in members:
        balances[m] = round(paid_map[m] - per_head, 2)

    # ---------------- SUMMARY CARDS ---------------- #

    st.subheader("📌 Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Expense", f"₹{total_expense:.2f}")
    col2.metric("👥 Members", no_of_members)
    col3.metric("🧾 Per Head", f"₹{per_head:.2f}")

    st.divider()

    # ---------------- SETTLEMENT TABLE ---------------- #

    st.subheader("📋 Settlement Table")

    settlement_data = []

    for name, balance in balances.items():

        if balance > 0:
            status = "Receives"
        elif balance < 0:
            status = "Pays"
        else:
            status = "Settled"

        settlement_data.append([name, balance, status])

    df = pd.DataFrame(
        settlement_data,
        columns=["Member", "Balance", "Status"]
    )

    st.dataframe(df, use_container_width=True)

    st.divider()

    # ---------------- EXPORT OPTION ---------------- #

    st.subheader("📤 Export Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name=f"{selected_group}_report.csv",
        mime="text/csv"
    )

else:
    st.warning("No expenses found for this group")