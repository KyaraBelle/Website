import streamlit as st
import stylesheet
from datetime import date
import re
import database
import oracledb
import pandas as pd

stylesheet.apply_stylesheet()

st.markdown("""
<div  class="title">
    <h1>Staff Main Menu</h1>
</div>

<div class="mainContainer">
    <p>Manage your employee information.</p>
</div>

""", unsafe_allow_html=True)

#Clear Staff Hiring Form
def clear_hiring_form():
    st.session_state.staff_first_name = ""
    st.session_state.staff_last_name = ""
    st.session_state.staff_position = ""
    st.session_state.staff_branchno = "B002"
    st.session_state.staff_dob = None
    st.session_state.staff_salary = 0
    st.session_state.staff_telephone = ""
    st.session_state.staff_mobile = ""
    st.session_state.staff_email = ""




#Staff Menu Tabs
hire_tab, update_tab = st.tabs(["Hire Staff", "Update Staff"])

#Hire Staff
with hire_tab:
    st.subheader("Staff Hiring Form")
    
    #Form
    with st.form("staff_hiring_form"):
        col1, col2 = st.columns(2)
        with col1:
            first_name = st.text_input("First Name", max_chars=50, key="staff_first_name")
            position = st.text_input("Position", max_chars=50, key="staff_position")
            
            #Calculate max DOB (min working age of 16 handled for leap years)
            today = date.today()
            try:
                max_dob = today.replace(year=today.year - 16)
            except ValueError:
                max_dob = today.replace(year=today.year - 16, day=28)
                
            dob = st.date_input("Date of Birth", 
                                value=None,
                                min_value=date(1900, 1, 1),
                                max_value=max_dob,
                                format="DD/MM/YYYY",
                                key= "staff_dob")
            
            telephone = st.text_input("Telephone",
                                      max_chars=4,
                                      placeholder="eg. 0123",
                                      help="Enter a 4-digit office telephone extension.",
                                      key="staff_telephone")

        with col2:
            last_name = st.text_input("Last Name", max_chars=50, key="staff_last_name")
            branchno = st.selectbox("Branch Number",
                                    ["B002", "B003", "B004", "B005", "B007"], 
                                    key="staff_branchno")
            salary = st.number_input("Salary", 
                                     min_value=0, 
                                     max_value=9999999, 
                                     step=1000, 
                                     key="staff_salary")
            mobile = st.text_input("Mobile",
                                   max_chars=16,
                                   placeholder="eg. 0712345 67891", 
                                   key="staff_mobile")
            
        email = st.text_input("Email Address",
                              max_chars=50,
                              placeholder="name@Dreamhome.co.uk",
                              key="staff_email")

        #Form Buttons
        btn1, btn2 = st.columns(2)
        with btn1:
            hire = st.form_submit_button("Hire Staff", type="primary",width="stretch")
        with btn2:
            st.form_submit_button("Cancel", type="secondary",width="stretch",on_click=clear_hiring_form)

        
    #Form Validation
    if hire:
        if not first_name.strip():
            st.error("First Name is required.")
        elif not last_name.strip():
            st.error("Last Name is required.")
        elif not position.strip():
            st.error("Position is required.")
        elif not dob:
            st.error("Date of Birth is required.")
        elif  salary <= 0:
            st.error("Salary must be greater than 0.")
        elif len(telephone) != 4 or not telephone.isdigit():
            st.error("Telephone must contain exactly 4 digits.")
        elif len(mobile.replace(" ", "")) != 11 or not mobile.replace(" ", "").isdigit():
            st.error("Mobile number must contain exactly 11 digits.")
        elif not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email):
            st.error("Please enter a valid email address.")
        else:
            try:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.callproc("Staff_hire_sp",[
                            first_name.strip(),
                            last_name.strip(),
                            position.strip(),
                            branchno,
                            dob,
                            salary,
                            telephone,
                            mobile,
                            email.strip()
                        ])
                st.success("Staff hired successfully.")

            except oracledb.Error as e:
                st.error(f"An error occurred while hiring staff: {e}")

    #Display Current Employees
        st.divider()
    st.subheader("Current Employees")

    try:
        with database.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM DH_STAFF
                    ORDER BY STAFFNO""")

                rows = cursor.fetchall()
                columns = [col[0] for col in cursor.description]
                staff_df = pd.DataFrame(rows, columns=columns)

        #Format Date of Birth
        staff_df["DOB"] = pd.to_datetime(
            staff_df["DOB"]
        ).dt.strftime("%d/%m/%Y")

        #Format Salary
        staff_df["SALARY"] = staff_df["SALARY"].apply(
            lambda salary: f"£{salary:,.0f}" if pd.notna(salary) else ""
        )

        #Rename Column Headers
        staff_df = staff_df.rename(columns={
            "STAFFNO": "Staff #",
            "FNAME": "Name",
            "LNAME": "Surname",
            "POSITION": "Position",
            "SEX": "Sex",
            "DOB": "Date of Birth",
            "SALARY": "Salary",
            "BRANCHNO": "Branch #",
            "TELEPHONE": "Telephone",
            "MOBILE": "Mobile",
            "EMAIL": "Email Address"
        })

        #Replace Empty Values
        staff_df = staff_df.fillna("")

        #Display Staff Table
        st.markdown(
            '<div class="tableContainer">' +
            staff_df.to_html(
                index=False,
                classes="dataTable",
                border=0,
                escape=True
            ) +
            '</div>',
            unsafe_allow_html=True
        )

    except oracledb.Error as e:
        st.error(f"An error occurred while retrieving staff data: {e}")
   

#Update Staff Info
with update_tab:
    st.subheader("Update Staff Information")