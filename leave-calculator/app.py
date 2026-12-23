from datetime import date

import streamlit as st

from leave_calculator import balance

st.title("Leave calculator")
start = st.date_input("Start date", date(2020, 1, 1), min_value=date(1970, 1, 1))
check = st.date_input("Date to check", date(2027, 6, 30))
carried_over = st.number_input("Days carried over", min_value=0.0, value=0.0, step=0.5)
taken = st.number_input("Days taken", min_value=0.0, value=0.0, step=0.5)

result = balance(start, check, carried_over, taken)
if result is None:
    st.warning("The date to check is before the start date.")
else:
    st.metric("Leave balance", f"{result:g} days")
