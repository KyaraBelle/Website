import streamlit as st
import stylesheet
stylesheet.apply_stylesheet()
st.markdown("""
<div  class="title">
    <h1>Dream Real Estate</h1>
</div>

<div class="mainContainer">
    <p>Welcome to Dream Real Estate!  Navigate through the options below.</p>
</div>

""", unsafe_allow_html=True)

#Buttons for navigation
with st.container(key="navBtns"):
    if st.button("Staff"):
        st.switch_page("Pages/staff.py")

    if st.button("Branch"):
        st.switch_page("Pages/branch.py")

    if st.button("Client"):
        st.switch_page("Pages/client.py")
