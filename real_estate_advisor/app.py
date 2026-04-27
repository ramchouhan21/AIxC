import streamlit as st
from config import PAGE_TITLE, PAGE_ICON
from modules.user_input import collect_user_input
from modules.ai_advisor import get_legal_advice

st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout="wide")

st.title("🏛️ AI Real Estate Legal Advisor (India)")
st.markdown("Strict Legal Evaluator for Property Buyers. Ensuring RERA Compliance and Minimizing Risk.")

property_data = collect_user_input()

if st.button("Evaluate Property Risk"):
    if not property_data['property_name']:
        st.error("Please enter the property name.")
    else:
        with st.spinner("Analyzing legal risks and RERA compliance..."):
            report = get_legal_advice(property_data)
            st.markdown("### 📋 Evaluation Report")
            st.markdown(report)
