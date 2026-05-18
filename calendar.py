import streamlit as st
import calendar
import datetime

st.set_page_config(layout="wide")
st.title("Calendar for year")
st.write("Enter a year to display the calendar for that year.")

year = st.number_input("Year", min_value=1, max_value=9999, value=datetime.datetime.now().year)

tc = calendar.TextCalendar()

for row in range(4):
    cols = st.columns(3)

    for col in range(3):
        month = row * 3 + col + 1
        with cols[col]:
            st.markdown(f"### {calendar.month_name[month]}")
            st.text(tc.formatmonth(year, month))
