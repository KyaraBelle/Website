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

    connection = database.get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT BRANCHNO
        FROM DH_BRANCH
        ORDER BY BRANCHNO
    """)

    branch_options = [row[0] for row in cursor.fetchall()]
    cursor.close()
    connection.close()
    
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
                                    branch_options,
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
   
#--------------------------------------------------------------------------------------------
#Update Staff Info
with update_tab:
    st.subheader("Update Staff Information")

    st.write("Edit the salary, telephone, mobile, or email address of any employee.")

    try:
        with database.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM DH_STAFF
                    ORDER BY STAFFNO""")

                rows = cursor.fetchall()
                columns = [col[0] for col in cursor.description]
                update_df = pd.DataFrame(rows, columns=columns)

        #Staff Dropdown Options
        staff_options = {None: "All Staff"}

        for _, employee in update_df.iterrows():
            staff_options[employee["STAFFNO"]] = (
                f"{employee['FNAME']} {employee['LNAME']} - {employee['POSITION']}"
            )

        #Distinguish Employees with Identical Names and Positions
        staff_labels = list(staff_options.values())

        for staffno, label in list(staff_options.items()):
            if staffno is not None:
                if staff_labels.count(label) > 1:
                    staff_options[staffno] = f"{label} ({staffno})"

        #Staff Selection
        selected_staff = st.selectbox(
            "Select Staff",
            options=list(staff_options.keys()),
            format_func=lambda staffno: staff_options[staffno],
            key="staff_update_selection"
        )

        #Filter Staff Records
        if selected_staff is None:
            filtered_df = update_df.copy()
        else:
            filtered_df = update_df[
                update_df["STAFFNO"] == selected_staff
            ].copy()

        filtered_df = filtered_df.reset_index(drop=True)

        #Format Date of Birth
        filtered_df["DOB"] = pd.to_datetime(filtered_df["DOB"])

        #Initialize Staff Grid Version
        if "staff_grid_version" not in st.session_state:
            st.session_state.staff_grid_version = 0

        #Display Update Confirmation
        if "staff_update_success" in st.session_state:
            st.success(st.session_state.staff_update_success)
            del st.session_state.staff_update_success

        #Staff Update Form
        with st.form("staff_update_form"):

            #Editable Staff Grid
            edited_df = st.data_editor(
                filtered_df,
                hide_index=True,
                width="stretch",
                num_rows="fixed",
                disabled=[
                    "STAFFNO",
                    "FNAME",
                    "LNAME",
                    "POSITION",
                    "SEX",
                    "DOB",
                    "BRANCHNO"
                ],
                column_config={
                    "STAFFNO": "Staff Number",
                    "FNAME": "First Name",
                    "LNAME": "Last Name",
                    "POSITION": "Position",
                    "SEX": "Sex",
                    "DOB": st.column_config.DateColumn(
                        "Date of Birth",
                        format="DD/MM/YYYY"
                    ),
                    "SALARY": st.column_config.NumberColumn(
                        "Salary",
                        format="£%d",
                        min_value=1,
                        max_value=9999999,
                        step=1
                    ),
                    "BRANCHNO": "Branch Number",
                    "TELEPHONE": "Telephone",
                    "MOBILE": "Mobile",
                    "EMAIL": "Email Address"
                },
                key=f"staff_update_grid_{selected_staff}_{st.session_state.staff_grid_version}"
            )

            #Form Buttons
            btn1, btn2 = st.columns(2)

            with btn1:
                update = st.form_submit_button(
                    "Save Changes",
                    type="primary",
                    width="stretch"
                )

            with btn2:
                cancel = st.form_submit_button(
                    "Cancel",
                    type="secondary",
                    width="stretch"
                )

        #Cancel Staff Update
        if cancel:
            st.session_state.staff_grid_version += 1
            st.rerun()

        #Update Staff Records
        if update:
            updated_count = 0
            valid_updates = []
            validation_errors = []

            #Editable Columns
            editable_columns = [
                "SALARY", "TELEPHONE", "MOBILE", "EMAIL"
            ]

            for _, employee in edited_df.iterrows():

                #Retrieve Original Record Using Staff Number
                staffno = employee["STAFFNO"]

                original = filtered_df[
                    filtered_df["STAFFNO"] == staffno
                ].iloc[0]

                #Identify Changed Fields
                changed_columns = []

                for column in editable_columns:
                    old_value = original[column]
                    new_value = employee[column]

                    if pd.isna(old_value) and pd.isna(new_value):
                        continue
                    elif pd.isna(old_value) or pd.isna(new_value):
                        changed_columns.append(column)
                    elif old_value != new_value:
                        changed_columns.append(column)

                #Check if Employee Information Has Changed
                if changed_columns:

                    salary = (
                        employee["SALARY"]
                        if pd.notna(employee["SALARY"])
                        else None
                    )

                    telephone = (
                        str(employee["TELEPHONE"])
                        if pd.notna(employee["TELEPHONE"])
                        else None
                    )

                    mobile = (
                        str(employee["MOBILE"])
                        if pd.notna(employee["MOBILE"])
                        else None
                    )

                    email = (
                        str(employee["EMAIL"])
                        if pd.notna(employee["EMAIL"])
                        else None
                    )

                    #Employee Name
                    employee_name = (
                        f"{employee['FNAME']} {employee['LNAME']} ({staffno})"
                    )

                    #Validate Salary
                    if "SALARY" in changed_columns:
                        if (
                            salary is None
                            or salary <= 0
                            or salary > 9999999
                            or salary != int(salary)
                        ):
                            validation_errors.append(
                                f"{employee_name}: Salary must be a whole number between 1 and 9,999,999."
                            )

                    #Validate Telephone
                    if "TELEPHONE" in changed_columns:
                        if (
                            telephone is None
                            or len(telephone) != 4
                            or not telephone.isdigit()
                        ):
                            validation_errors.append(
                                f"{employee_name}: Telephone must contain exactly 4 digits."
                            )

                    #Validate Mobile
                    if "MOBILE" in changed_columns:
                        if (
                            mobile is None
                            or len(mobile) > 16
                            or len(mobile.replace(" ", "")) != 11
                            or not mobile.replace(" ", "").isdigit()
                        ):
                            validation_errors.append(
                                f"{employee_name}: Mobile must contain exactly 11 digits and fit within 16 characters."
                            )

                    #Validate Email
                    if "EMAIL" in changed_columns:
                        if (
                            email is None
                            or len(email) > 50
                            or not re.fullmatch(
                                r"[^@\s]+@[^@\s]+\.[^@\s]+", email
                            )
                        ):
                            validation_errors.append(
                                f"{employee_name}: Please enter a valid email address."
                            )

                    #Store Employee Update
                    valid_updates.append([
                        staffno,
                        salary,
                        telephone,
                        mobile,
                        email
                    ])

            #Display Validation Errors
            if validation_errors:
                for error in validation_errors:
                    st.error(error)

                st.warning("No changes were saved. Please correct the errors.")

            #Check if No Changes Were Made
            elif not valid_updates:
                st.info("No changes were made.")

            #Update Database
            else:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:

                        for employee_update in valid_updates:

                            #Convert Salary to Integer
                            if employee_update[1] is not None:
                                employee_update[1] = int(employee_update[1])

                            #Call Staff Update Procedure
                            cursor.callproc(
                                "Staff_update_sp",
                                employee_update
                            )

                            updated_count += 1

                #Store Update Confirmation
                st.session_state.staff_update_success = (
                    f"{updated_count} staff record(s) updated successfully!"
                )

                #Refresh Staff Records
                st.session_state.staff_grid_version +=1
                st.rerun()

    except oracledb.Error as e:
        st.error(f"An error occurred while processing staff data: {e}")