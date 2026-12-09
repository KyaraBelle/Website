import streamlit as st
def apply_stylesheet():
    st.markdown("""
    <style>

        /*Global Colour Scheme*/
        :root {
            --primary: #1B2D45;
            --secondary: #C5A572;
            --background: #F5F6F8;
            --surface: #FFFFFF;
            --text: #333333;
            --border: #D9DEE5;
            --hover: color-mix(in srgb, var(--primary) 85%, white 15%);
            --header-height: 90px;
        }

        /*Main Application*/
        .stApp {
        background-color: var(--background);
        color: var(--text);
        }
        /*Main Content Spacing*/
        .stMain {
            padding-top: 0px;
        }

        /*Sidebar*/
        [data-testid="stSidebar"] {
            background-color: var(--primary);
            top: var(--header-height);
            height: calc(100dvh - var(--header-height));
        }

        /*Sidebar Expanded Width*/
        [data-testid="stSidebar"][aria-expanded="true"] {
            width: 220px !important;
            min-width: 220px !important;
            max-width: 220px !important;
        }

        /*Sidebar Links*/
        [data-testid="stSidebarNav"] a {
            color: var(--surface);
            border-radius: 6px;
            margin: 4px 0;
            transition: all 0.2s ease;
        }   

        /*Sidebar Nav*/  
        [data-testid="stSidebarNav"] a span {
            color: var(--surface);
            font-weight: 500;
        }
        [data-testid="stSidebarNav"] a:not([aria-current="page"]):hover {
            background-color: var(--hover);
        }
        [data-testid="stSidebarNav"] a:not([aria-current="page"]):hover span {
            color: var(--surface);
        }

        /*Active Nav*/
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background-color: var(--secondary);
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] span {
            color: var(--primary);
            font-weight: 600;
        }
   
        /*Sidebar Collapse Button*/
        [data-testid="stSidebarHeader"] button,
        [data-testid="stSidebarHeader"] button span,
        [data-testid="stSidebarHeader"] button svg {
            color: var(--surface) !important;
            opacity: 1 !important;
            visibility: visible !important;
        }
        [data-testid="stSidebarHeader"] button:hover {
            background-color: var(--secondary) !important;
            border-radius: 6px;
        }
        [data-testid="stSidebarHeader"] button:hover span,
        [data-testid="stSidebarHeader"] button:hover svg {
            color: var(--primary) !important;
        }

        /*Sidebar Expand Button*/
        [data-testid="stExpandSidebarButton"],
        [data-testid="stExpandSidebarButton"] span {
            color: var(--surface) !important;
        }
        [data-testid="stExpandSidebarButton"] :hover {
            background-color: var(--secondary) !important;
            border-radius: 6px;
        }
        [data-testid="stExpandSidebarButton"] :hover span{
            color: var(--primary) !important;
        }

        /*Website Banner*/
        .stAppHeader {
            background-color: var(--primary);
            border-bottom: 4px solid var(--secondary);
            height: var(--header-height);
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            z-index: 999;
        }
        /*Company Name*/
        .stAppHeader::before {
            content: "DREAM HOME";
            position: absolute;
            top: 12px;
            left: 50%;
            transform: translateX(-50%);
            color: var(--surface);
            font-size: 30px;
            font-weight: 700;
            letter-spacing: 4px;
            pointer-events: none;
          
        }
        .stAppHeader::after {
            content: "REAL ESTATE";
            position: absolute;
            top: 50px;
            left: 50%;
            transform: translateX(-50%);
            color: var(--secondary);
            font-size: 14px;
            letter-spacing: 6px;
            pointer-events: none;
}


       
    
       /*Page Title*/
        .title {
            text-align: center;
        }
        .title h1{
            color: var(--primary);
            font-size: 42px;
            font-weight: 700;
            margin-bottom: 10px;
        }

        /*Main Container*/
        .mainContainer {
            text-align: center;
            color: var(--text);
            font-size: 16px;
        }

        /*Headings*/
        h2, h3 {
            color: var(--primary) !important;
        }
        
        /*Home Nav Buttons*/
        .st-key-navBtns {
            display: flex;
            justify-content: center;
            gap: 15px;
            flex-direction: row;
            flex-wrap: wrap
        }
        .st-key-navBtns button {
        background-color: var(--primary);
        color: var(--surface);
        border: 1px solid var(--primary);
        width: 150px;
        padding: 12px 20px;
        font-size: 16px;
        font-weight: 600;
        transition: all 0.2 ease;
        }
        .st-key-navBtns button:hover {
        background-color: var(--secondary);
        color: var(--primary);
        border-color: var(--secondary);
        }


        /*Staff*/

        /*Tabs Container*/
.stTabs [role="tablist"] {
    gap: 20px;
}

/*Tabs*/
.stTabs [role="tab"] {
    color: var(--text);
    padding: 12px 20px;
    border-radius: 6px 6px 0 0;
    transition: all 0.2s ease;
}

/*Tab Text*/
.stTabs [role="tab"] p {
    font-size: 16px;
    font-weight: 500;
    color: inherit;
}

/*Tab Hover*/
.stTabs [aria-selected="false"]:hover {
    background-color: var(--hover);
    color: var(--surface);
}

/*Active Tab*/
.stTabs [aria-selected="true"] {
    color: var(--primary);
}

/*Active Tab Text*/
.stTabs [aria-selected="true"] p {
    font-weight: 600;
}

/*Active Tab Indicator*/
.stTabs .react-aria-SelectionIndicator {
    background-color: var(--secondary) !important;
    border-color: var(--secondary) !important;
    height: 3px;
}

/*Tab Bottom Border*/
.stTabs [role="tablist"]::after {
    background-color: var(--border);
}

/*Form Container*/
.stForm {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 25px;
}

/*Input Labels*/
.stTextInput label p,
.stNumberInput label p,
.stDateInput label p,
.stSelectbox label p {
    color: var(--primary);
    font-size: 14px;
    font-weight: 600;
}

/*Input Fields*/
.stTextInput [data-testid="stTextInputRootElement"],
.stNumberInput [data-testid="stNumberInputContainer"],
.stDateInput [data-testid="stDateInputField"],
.stSelectbox .react-aria-ComboBox [role="group"] {
    background-color: var(--background);
    border: 1px solid var(--border);
    border-radius: 6px;
    transition: all 0.2s ease;
}

/*Input Text*/
.stTextInput input,
.stNumberInput input,
.stDateInput .react-aria-DateField,
.stSelectbox input {
    color: var(--text);
}

/*Input Hover*/
.stTextInput [data-testid="stTextInputRootElement"]:hover,
.stNumberInput [data-testid="stNumberInputContainer"]:hover,
.stDateInput [data-testid="stDateInputField"]:hover,
.stSelectbox .react-aria-ComboBox [role="group"]:hover {
    border-color: var(--primary);
}

/*Input Focus*/
.stTextInput [data-testid="stTextInputRootElement"]:focus-within,
.stNumberInput [data-testid="stNumberInputContainer"]:focus-within,
.stDateInput [data-testid="stDateInputField"]:focus-within,
.stSelectbox .react-aria-ComboBox [role="group"]:focus-within,
.stSelectbox [role="group"][data-focus-within="true"] {
    border-color: var(--secondary) !important;
    box-shadow: 0 0 0 1px var(--secondary) !important;
    outline: none !important;
}

/*Date Segment Focus*/
.stDateInput [role="spinbutton"]:focus {
    background-color: var(--secondary) !important;
    color: var(--primary) !important;
    outline: none !important;
}

/*Calendar Date Highlight*/
.react-aria-CalendarGridBody [role="button"]:hover,
.react-aria-CalendarGridBody [role="button"]:focus,
.react-aria-CalendarGridBody [role="button"][data-focused="true"] {
    border-color: var(--secondary) !important;
    outline-color: var(--secondary) !important;
    box-shadow: inset 0 0 0 1px var(--secondary) !important;
}

/*Calendar Selected Date*/
.react-aria-CalendarGridBody [role="button"][data-selected="true"] {
    background-color: var(--secondary) !important;
    border-color: var(--secondary) !important;
    color: var(--primary) !important;
}
/*Dropdown Arrow*/
.stSelectbox button[aria-haspopup="listbox"] svg {
    color: var(--primary);
}

/*Form Buttons*/
.stFormSubmitButton button {
    border-radius: 6px;
    padding: 10px 20px;
    font-weight: 600;
    transition: all 0.2s ease;
}

/*Primary Form Button*/
.stFormSubmitButton button[kind="primaryFormSubmit"] {
    background-color: var(--primary);
    color: var(--surface);
    border: 1px solid var(--primary);
}

/*Primary Form Button Hover*/
.stFormSubmitButton button[kind="primaryFormSubmit"]:hover {
    background-color: var(--secondary);
    color: var(--primary);
    border-color: var(--secondary);
}

/*Secondary Form Button*/
.stFormSubmitButton button[kind="secondaryFormSubmit"] {
    background-color: var(--surface);
    color: var(--primary);
    border: 1px solid var(--primary);
}

/*Secondary Form Button Hover*/
.stFormSubmitButton button[kind="secondaryFormSubmit"]:hover {
    background-color: var(--hover);
    color: var(--surface);
    border-color: var(--hover);
}

/*Delete Form Button Hover*/
.st-key-branch_delete_button button[kind="secondaryFormSubmit"]:hover,
.st-key-client_delete_button button[kind="secondaryFormSubmit"]:hover {
    background-color: #dc2626;
    color: var(--surface);
    border-color: #dc2626;
}

/*Form Button Focus*/
.stFormSubmitButton button:focus-visible {
    outline: 2px solid var(--secondary);
    outline-offset: 2px;
    box-shadow: none;
}

/*Table Container*/
.tableContainer {
    width: 100%;
    overflow: auto;
    max-height: 400px;
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
}

/*Data Table*/
.dataTable {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 14px;
    color: var(--text);
    margin: 0;
}

/*Table Header*/
.dataTable thead th {
    background-color: var(--primary);
    color: var(--surface);
    font-weight: 600;
    text-align: left;
    padding: 12px 16px;
    white-space: nowrap;
    position: sticky;
    top: 0;
    z-index: 1;
}

/*Table Cells*/
.dataTable tbody td {
    padding: 12px 16px;
    border-bottom: 1px solid var(--border);
    white-space: nowrap;
    text-align: left;
}

/*Odd Table Rows*/
.dataTable tbody tr:nth-child(odd) {
    background-color: var(--surface);
}

/*Even Table Rows*/
.dataTable tbody tr:nth-child(even) {
    background-color: var(--background);
}

/*Table Row Hover*/
.dataTable tbody tr:hover {
    background-color: var(--table-hover);
}

/*Last Table Row*/
.dataTable tbody tr:last-child td {
    border-bottom: none;
}

/*Data Editor Container*/
.stDataFrame {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 5px;
    transition: border-color 0.2s ease;
}

/*Data Editor Container Hover*/
.stDataFrame:hover {
    border-color: var(--secondary);
}

/*Data Editor Container Focus*/
.stDataFrame:focus-within {
    border-color: var(--primary);
}

/*Data Editor Inner Grid*/
.stDataFrameGlideDataEditor {
    border-radius: 6px;
    overflow: hidden;
}

/*Data Editor Toolbar*/
.stDataFrame [data-testid="stElementToolbar"] {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 3px;
}

/*Data Editor Toolbar Buttons*/
.stDataFrame [data-testid="stElementToolbar"] button {
    color: var(--primary);
    border-radius: 4px;
    transition: all 0.2s ease;
}

/*Data Editor Toolbar Button Hover*/
.stDataFrame [data-testid="stElementToolbar"] button:hover {
    background-color: var(--secondary);
    color: var(--primary);
}



    </style>
""", unsafe_allow_html=True)