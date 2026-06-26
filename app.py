import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("💰 Expense Tracker")

# Input fields
date = st.date_input("Date")
category = st.text_input("Category")
amount = st.number_input("Amount", min_value=0.0, step=0.01)
add_expense = st.button("Add Expense")

# Data storage
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'Category', 'Amount'])

# Add new expense
if add_expense:
    new_expense = pd.DataFrame({'Date':[date], 'Category':[category], 'Amount':[amount]})
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

# Display expenses
st.subheader("All Expenses")
st.dataframe(st.session_state.expenses)

# Plot expenses by category
if not st.session_state.expenses.empty:
    st.subheader("Expenses by Category")
    cat_data = st.session_state.expenses.groupby('Category')['Amount'].sum()
    fig, ax = plt.subplots()
    ax.bar(cat_data.index, cat_data.values, color='teal')
    plt.xticks(rotation=45)
    st.pyplot(fig)
