import streamlit as st

st.set_page_config(page_title="Expense Tracker")

st.title("💰 Expense Tracker")
st.write("Welcome to my Python Capstone Project!")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

amount = st.number_input("Enter expense amount", min_value=0.0)
category = st.text_input("Enter expense category")
description = st.text_input("Description")

if st.button("Add Expense"):
    if amount > 0 and category:
        st.session_state.expenses.append({
            "Amount": amount,
            "Category": category,
            "Description": description
        })
        st.success("Expense added successfully!")
    else:
        st.warning("Enter a valid amount and category.")

st.subheader("Your Expenses")

if st.session_state.expenses:
    st.dataframe(st.session_state.expenses)
    total = sum(e["Amount"] for e in st.session_state.expenses)
    st.metric("Total Expenses", f"₹{total:.2f}")
else:
    st.info("No expenses added yet.")
