import streamlit as st
st.set_page_config(
    page_title="Dream Home Real Estate",
    layout="wide"
)

#Pages
home_page = st.Page("Pages/home.py", title="Home", default=True)
staff_page = st.Page("Pages/staff.py", title="Staff")
branch_page = st.Page("Pages/branch.py", title="Branch")
client_page = st.Page("Pages/client.py", title="Client")

#Navigation
pg = st.navigation([home_page, staff_page, branch_page, client_page])

#Display Selected Page
pg.run()
