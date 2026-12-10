import streamlit as st
import stylesheet
import database
import oracledb
import pandas as pd
import re

stylesheet.apply_stylesheet()



st.markdown("""
<div class="title">
    <h1>Branch Main Menu</h1>
</div>

<div class="mainContainer">
    <p>Manage your branch information.</p>
</div>

""", unsafe_allow_html=True)

class Branch:
    rows = []
    numbers = [row[0] for row in rows]
    by_number = {row[0]: row for row in rows}

    def __init__(self):
        self.refresh()

    def refresh(self):    
        try:
            with database.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        SELECT BRANCHNO, STREET, CITY, POSTCODE
                        FROM DH_BRANCH
                        ORDER BY BRANCHNO""")
                    self.rows = cursor.fetchall()
                    self.numbers = [row[0] for row in self.rows]
                    self.by_number = {row[0]: row for row in self.rows}
        except oracledb.Error as e:
            st.error(f"An error occurred while retrieving branch data: {e}")

    def showList(self):
        st.divider()
        st.subheader("Current Branches")

        branch_df = pd.DataFrame(
            self.rows,
            columns=["BRANCHNO", "STREET", "CITY", "POSTCODE"],
        )
        branch_df = branch_df.rename(columns={
            "BRANCHNO": "Branch #",
            "STREET": "Street",
            "CITY": "City",
            "POSTCODE": "Postcode",
        }).fillna("")

        st.markdown(
        '<div class="tableContainer">' +
        branch_df.to_html(
            index=False,
            classes="dataTable",
            border=0,
            escape=True,
        ) +
        '</div>',
        unsafe_allow_html=True,
        )

branch = Branch()

id_tab ,add_tab, update_tab = st.tabs(["Lookup Branch", "Add Branch", "Update Branch"])


with id_tab:
    st.subheader("Identify Branch address")
    branch.refresh()

    if branch.numbers:
        branch_column, street_column, city_column = st.columns(3)
        with branch_column:
            selected_branch = st.selectbox(
                "Branch Number",
                branch.numbers,
                key="branch_get_selection",
            )
        current_branch = branch.by_number[selected_branch]

            # for task 2-1
        r_address = ""            
        try:
            with database.get_connection() as connection:
                with connection.cursor() as cursor:
                    r_address = cursor.callfunc("get_branch_address", str, [current_branch[0]])
        except oracledb.Error as e:
            st.error(f"An error occurred while adding the branch: {e}")

        with street_column:
            st.write("Address:", r_address or "")

    else:
        st.info("There are no branches available to look up.")

        
with add_tab:
    st.subheader("Branch Creation Form")

    with st.form("branch_creation_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            street = st.text_input("Street", key="branch_new_street")
        with col2:
            city = st.text_input("City", key="branch_new_city")            

        with col3:
            postcode = st.text_input("Postcode", key="branch_new_postcode")

        btn1, btn2 = st.columns(2)
        with btn1:
            add_branch = st.form_submit_button(
                "Add Branch", type="primary", width="stretch"
            )
        with btn2:
            st.form_submit_button(
                "Cancel",
                type="secondary",
                width="stretch",
                on_click=lambda: st.session_state.update({
                    "branch_new_street": "",
                    "branch_new_city": "",
                    "branch_new_postcode": "",
                }),
            )

    if add_branch:
        street = street.strip()
        city = city.strip()
        postcode = postcode.strip().upper()

        if not street:
            st.error("Street is required.")
        elif not city:
            st.error("City is required.")
        elif not postcode:
            st.error("Postcode is required.")
        elif not re.fullmatch(r"(?:GIR 0AA|[A-Z]{1,2}\d[A-Z\d]? \d[A-Z]{2})", postcode):
            st.error("Please enter a valid UK postcode (e.g. SW1A 1AA).")
        else:
            try:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.callproc("new_branch", [
                            street,
                            city,
                            postcode,
                        ])
                st.success("Branch added successfully.")                
                branch.refresh()
            except oracledb.Error as e:
                st.error(f"An error occurred while adding the branch: {e}")
            

with update_tab:
    st.subheader("Update Branch Information")

    if branch.numbers:
        selected_branch = st.selectbox(
            "Branch Number",
            branch.numbers,
            key="branch_update_selection",
        )
        current_branch = branch.by_number[selected_branch]

        with st.form("branch_update_form"):
            col1, col2, col3 = st.columns(3)
            with col1:
                street = st.text_input(
                    "Street",
                    value=current_branch[1] or "",
                    key=f"branch_update_street_{selected_branch}",
                )
            with col2:
                city = st.text_input(
                    "City",
                    value=current_branch[2] or "",
                    key=f"branch_update_city_{selected_branch}",
                )
            with col3:
                postcode = st.text_input(
                    "Postcode",
                    value=current_branch[3] or "",
                    key=f"branch_update_postcode_{selected_branch}",
                )

            btn1, btn2, btn3 = st.columns(3)
            with btn1:
                update_branch = st.form_submit_button(
                    "Update Branch", type="primary", width="stretch"
                    )

            with btn2:
                st.form_submit_button(
                    "Cancel",
                    type="secondary",
                    width="stretch",
                    on_click=lambda: st.session_state.update({
                        f"branch_update_street_{selected_branch}": current_branch[1] or "",
                        f"branch_update_city_{selected_branch}": current_branch[2] or "",
                        f"branch_update_postcode_{selected_branch}": current_branch[3] or "",
                    }),
                )
                
            with btn3:
                delete_branch =st.form_submit_button(
                    "Delete",
                    type="secondary",
                    width="stretch",
                    key="branch_delete_button",
                )

            

        if update_branch:
            street = street.strip()
            city = city.strip()
            postcode = postcode.strip().upper()

            if not street:
                st.error("Street is required.")
            elif not city:
                st.error("City is required.")
            elif not postcode:
                st.error("Postcode is required.")
            elif not re.fullmatch(r"(?:GIR 0AA|[A-Z]{1,2}\d[A-Z\d]? \d[A-Z]{2})", postcode):
                st.error("Please enter a valid UK postcode (e.g. SW1A 1AA).")
            else:
                try:
                    with database.get_connection() as connection:
                        with connection.cursor() as cursor:
                            cursor.callproc("update_branch", [
                                selected_branch,
                                street,
                                city,
                                postcode,
                            ])
                    st.success("Branch updated successfully.")
                    branch.refresh()

                except oracledb.Error as e:
                    st.error(f"An error occurred while updating the branch: {e}")

        if delete_branch:
            try:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.callproc("delete_branch", [selected_branch])
                    #connection.commit()
                st.success("Branch successfully removed.")
                branch.refresh()
                



            except oracledb.Error as e:
                st.error(f"An error occurred while deleting the branch: {e}")
    else:
        st.info("There are no branches available to update.")

    branch.showList()

