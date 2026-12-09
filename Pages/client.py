import streamlit as st
import stylesheet
import database
import oracledb
import pandas as pd

stylesheet.apply_stylesheet()

st.markdown("""
<div class="title">
    <h1>Client Main Menu</h1>
</div>

<div class="mainContainer">
    <p>Manage your client information.</p>
</div>

""", unsafe_allow_html=True)


class Client:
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
                        SELECT CLIENTNO, FNAME, LNAME, TELNO, STREET, CITY,
                               EMAIL, PREFTYPE, MAXRENT
                        FROM DH_CLIENT
                        ORDER BY CLIENTNO""")
                    self.rows = cursor.fetchall()
                    self.numbers = [row[0] for row in self.rows]
                    self.by_number = {row[0]: row for row in self.rows}
        except oracledb.Error as e:
            st.error(f"An error occurred while retrieving client data: {e}")

    def showList(self):
        st.divider()
        st.subheader("Current Clients")

        client_df = pd.DataFrame(
            self.rows,
            columns=[
                "CLIENTNO",
                "FNAME",
                "LNAME",
                "TELNO",
                "STREET",
                "CITY",
                "EMAIL",
                "PREFTYPE",
                "MAXRENT",
            ],
        )
        client_df = client_df.rename(columns={
            "CLIENTNO": "Client #",
            "FNAME": "First Name",
            "LNAME": "Last Name",
            "TELNO": "Telephone",
            "STREET": "Street",
            "CITY": "City",
            "EMAIL": "Email",
            "PREFTYPE": "Preferred Property Type",
            "MAXRENT": "Maximum Rent",
        }).fillna("")

        st.markdown(
            '<div class="tableContainer">' +
            client_df.to_html(
                index=False,
                classes="dataTable",
                border=0,
                escape=True,
            ) +
            '</div>',
            unsafe_allow_html=True,
        )


client = Client()

lookup_tab, add_tab, update_tab = st.tabs(
    ["Lookup Client", "Add Client", "Update Client"]
)

with lookup_tab:
    st.subheader("Identify Client Information")
    client.refresh()

    if client.numbers:
        selected_client = st.selectbox(
            "Client Number",
            client.numbers,
            key="client_get_selection",
        )
        current_client = client.by_number[selected_client]
        details = [
            ("First Name", current_client[1]),
            ("Last Name", current_client[2]),
            ("Telephone", current_client[3]),
            ("Street", current_client[4]),
            ("City", current_client[5]),
            ("Email", current_client[6]),
            ("Preferred Property Type", current_client[7]),
            ("Maximum Rent", current_client[8]),
        ]

        for start in range(0, len(details), 4):
            detail_columns = st.columns(4)
            for column, (label, value) in zip(
                detail_columns, details[start:start + 4]
            ):
                with column:
                    st.write(
                        f"{label}:",
                        value if value is not None else "",
                    )
    else:
        st.info("There are no clients available to look up.")


with add_tab:
    st.subheader("Client Creation Form")

    with st.form("client_creation_form"):
        col1, col2, col3, col4, = st.columns(4)    

        with col1:
            first_name = st.text_input("First Name", key="client_new_fname")
        with col2:
            last_name = st.text_input("Last Name", key="client_new_lname")
        with col3:
            telephone = st.text_input("Telephone", key="client_new_telno")
        with col4:
            street = st.text_input("Street", key="client_new_street")
        
        col1, col2, col3, col4, = st.columns(4)

        with col1:
            city = st.text_input("City", key="client_new_city")
        with col2:
            email = st.text_input("Email", key="client_new_email")
        with col3:
            preferred_type = st.text_input(
                "Preferred Property Type",
                key="client_new_preftype",
            )
        with col4:
            max_rent = st.number_input(
                "Maximum Rent",
                min_value=0.0,
                step=100.0,
                format="%.2f",
                key="client_new_maxrent",
            )

        btn1, btn2 = st.columns(2)
        with btn1:
            add_client = st.form_submit_button(
                "Add Client", type="primary", width="stretch"
            )
        with btn2:
            st.form_submit_button(
                "Cancel",
                type="secondary",
                width="stretch",
                on_click=lambda: st.session_state.update({
                    "client_new_number": 1,
                    "client_new_fname": "",
                    "client_new_lname": "",
                    "client_new_telno": "",
                    "client_new_street": "",
                    "client_new_city": "",
                    "client_new_email": "",
                    "client_new_preftype": "",
                    "client_new_maxrent": 0.0,
                }),
            )

    if add_client:
        first_name = first_name.strip()
        last_name = last_name.strip()
        telephone = telephone.strip()
        street = street.strip()
        city = city.strip()
        email = email.strip()
        preferred_type = preferred_type.strip()

        if not first_name:
            st.error("First name is required.")
        elif not last_name:
            st.error("Last name is required.")
        elif not telephone:
            st.error("Telephone is required.")
        elif not street:
            st.error("Street is required.")
        elif not city:
            st.error("City is required.")
        elif not email:
            st.error("Email is required.")
        elif not preferred_type:
            st.error("Preferred property type is required.")
        else:
            try:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.callproc("new_client", [
                            first_name,
                            last_name,
                            telephone,
                            street,
                            city,
                            email,
                            preferred_type,
                            max_rent,
                        ])
                st.success("Client added successfully.")
                client.refresh()
            except oracledb.Error as e:
                st.error(f"An error occurred while adding the client: {e}")


with update_tab:
    st.subheader("Update Client Information")

    if client.numbers:
        selected_client = st.selectbox(
            "Client Number",
            client.numbers,
            key="client_update_selection",
        )
        current_client = client.by_number[selected_client]

        with st.form("client_update_form"):
            col1, col2, col3 = st.columns(3)
            with col1:
                first_name = st.text_input(
                    "First Name",
                    value=current_client[1] or "",
                    key=f"client_update_fname_{selected_client}",
                )
            with col2:
                last_name = st.text_input(
                    "Last Name",
                    value=current_client[2] or "",
                    key=f"client_update_lname_{selected_client}",
                )
            with col3:
                telephone = st.text_input(
                    "Telephone",
                    value=current_client[3] or "",
                    key=f"client_update_telno_{selected_client}",
                )

            col1, col2, col3 = st.columns(3)
            with col1:
                street = st.text_input(
                    "Street",
                    value=current_client[4] or "",
                    key=f"client_update_street_{selected_client}",
                )
            with col2:
                city = st.text_input(
                    "City",
                    value=current_client[5] or "",
                    key=f"client_update_city_{selected_client}",
                )
            with col3:
                email = st.text_input(
                    "Email",
                    value=current_client[6] or "",
                    key=f"client_update_email_{selected_client}",
                )

            col1, col2 = st.columns(2)
            with col1:
                preferred_type = st.text_input(
                    "Preferred Property Type",
                    value=current_client[7] or "",
                    key=f"client_update_preftype_{selected_client}",
                )
            with col2:
                max_rent = st.number_input(
                    "Maximum Rent",
                    min_value=0.0,
                    value=float(current_client[8] or 0),
                    step=100.0,
                    format="%.2f",
                    key=f"client_update_maxrent_{selected_client}",
                )

            btn1, btn2, btn3 = st.columns(3)
            with btn1:
                update_client = st.form_submit_button(
                    "Update Client", type="primary", width="stretch"
                )

            with btn2:
                st.form_submit_button(
                    "Cancel",
                    type="secondary",
                    width="stretch",
                    on_click=lambda: st.session_state.update({
                        f"client_update_fname_{selected_client}": current_client[1] or "",
                        f"client_update_lname_{selected_client}": current_client[2] or "",
                        f"client_update_telno_{selected_client}": current_client[3] or "",
                        f"client_update_street_{selected_client}": current_client[4] or "",
                        f"client_update_city_{selected_client}": current_client[5] or "",
                        f"client_update_email_{selected_client}": current_client[6] or "",
                        f"client_update_preftype_{selected_client}": current_client[7] or "",
                        f"client_update_maxrent_{selected_client}": float(current_client[8] or 0),
                    }),
                )

            with btn3:
                delete_client = st.form_submit_button(
                    "Delete",
                    type="secondary",
                    width="stretch",
                    key="client_delete_button",
                )

        if update_client:
            first_name = first_name.strip()
            last_name = last_name.strip()
            telephone = telephone.strip()
            street = street.strip()
            city = city.strip()
            email = email.strip()
            preferred_type = preferred_type.strip()

            if not first_name:
                st.error("First name is required.")
            elif not last_name:
                st.error("Last name is required.")
            elif not telephone:
                st.error("Telephone is required.")
            elif not street:
                st.error("Street is required.")
            elif not city:
                st.error("City is required.")
            elif not email:
                st.error("Email is required.")
            elif not preferred_type:
                st.error("Preferred property type is required.")
            else:
                try:
                    with database.get_connection() as connection:
                        with connection.cursor() as cursor:
                            cursor.callproc("update_client", [
                                selected_client,
                                first_name,
                                last_name,
                                telephone,
                                street,
                                city,
                                email,
                                preferred_type,
                                max_rent,
                            ])
                    st.success("Client updated successfully.")
                    client.refresh()
                except oracledb.Error as e:
                    st.error(f"An error occurred while updating the client: {e}")

        if delete_client:
            try:
                with database.get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.callproc("delete_client", [selected_client])
                st.success("Client successfully removed.")
                client.refresh()
            except oracledb.Error as e:
                st.error(f"An error occurred while deleting the client: {e}")
    else:
        st.info("There are no clients available to update.")

    client.showList()
