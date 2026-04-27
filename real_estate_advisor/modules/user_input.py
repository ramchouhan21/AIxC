import streamlit as st

def collect_user_input():
    st.sidebar.header("Property Details")
    property_name = st.sidebar.text_input("Property Name / Project Name")
    state = st.sidebar.selectbox("State", ["Maharashtra", "Karnataka", "Delhi", "Uttar Pradesh", "Haryana", "Other"])
    builder_name = st.sidebar.text_input("Builder / Developer Name")
    
    rera_number = st.sidebar.text_input("RERA Registration Number (if any)")
    
    st.sidebar.header("Property Status")
    status = st.sidebar.selectbox("Project Status", ["Under Construction", "Ready to Move", "Plot"])
    
    st.sidebar.header("Available Documents")
    has_title_deed = st.sidebar.checkbox("Title Deed")
    has_encumbrance_cert = st.sidebar.checkbox("Encumbrance Certificate")
    has_approved_plan = st.sidebar.checkbox("Approved Building Plan")
    has_oc = st.sidebar.checkbox("Occupancy Certificate (OC)")
    
    return {
        "property_name": property_name,
        "state": state,
        "builder_name": builder_name,
        "rera_number": rera_number,
        "status": status,
        "documents": {
            "title_deed": has_title_deed,
            "encumbrance_certificate": has_encumbrance_cert,
            "approved_plan": has_approved_plan,
            "occupancy_certificate": has_oc
        }
    }
