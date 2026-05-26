import streamlit as st
from utils.database import (
    create_tables,
    create_group,
    add_member,
    get_groups,
    delete_group,
    get_group_details
)

# Page config
st.set_page_config(
    page_title="PG Expense Splitter",
    page_icon="💰",
    layout="wide"
)

create_tables()

# Title
st.title("💰 PG Expense Splitter")
st.write("Manage your PG expenses easily")
st.divider()

st.subheader("Create Group")
group_name = st.text_input("Enter Group Name")

num_members = st.number_input(
    "Number of Members",
    min_value=1,
    max_value=20,
    step=1
)

members = []

for i in range (num_members):
    member = st.text_input(
        f"Member {i+1} Name",
        key=f"member_{i}"
    )
    if member:
        members.append(member)

# Save
if st.button("Create Group"):
    if not group_name:
        st.error("Please Enter Group Name")

    elif len(members) != num_members:
        st.error("Please Enter All Members Names")

    else:
        group_id = create_group(group_name)

        for member in members:
            add_member(group_id, member)

        st.success("Group Created Successfully")

# Show Group
st.divider()

st.subheader("📋 Existing Groups")

groups = get_groups()

if groups:
    for group in groups:

        group_id = group[0]
        group_name = group[1]

        col1, col2 = st.columns([3, 2])

        with col1:
            st.write(f"🏠 {group_name}")

        with col2:

            if st.button("Open", key=f"open_{group_id}"):

                st.session_state["group_id"] = group_id
                st.session_state["group_name"] = group_name
                st.success(f"Selected {group_name}")
                st.session_state["show_group_info"] = True

            if st.button("🗑️ Delete", key=f"del_{group_id}"):

                delete_group(group_id)
                st.warning(f"{group_name} deleted")

                st.rerun()

else:
    st.info("No groups created yet")


if "group_id" in st.session_state and st.session_state.get("show_group_info"):

    details = get_group_details(st.session_state["group_id"])

    st.divider()

    st.subheader("📊 Group Overview")

    st.markdown(f"### 🏠 {details['group_name']}")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("👥 Members", len(details["members"]))

    with col2:
        st.metric("💰 Total Expense", f"₹{details['total_expenses']}")

    with col3:
        st.metric("🧾 Transactions", details["transactions"])

    st.write("### 👥 Members List")

    for m in details["members"]:
        st.write(f"✅ {m}")