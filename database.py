import oracledb
import streamlit as st


#Oracle Database Connection
def get_connection():
    connection = oracledb.connect(
        user=st.secrets["oracle"]["username"],
        password=st.secrets["oracle"]["password"],
        host=st.secrets["oracle"]["hostname"],
        port=st.secrets["oracle"]["port"],
        service_name=st.secrets["oracle"]["service_name"]
    )
    return connection