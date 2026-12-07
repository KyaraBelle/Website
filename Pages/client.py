import streamlit as st
import stylesheet
stylesheet.apply_stylesheet()
st.markdown("""
<div  class="title">
    <h1>Client Main Menu</h1>
</div>

<div class="mainContainer">
    <p>Welcome to the Client Page!</p>
</div>

""", unsafe_allow_html=True)