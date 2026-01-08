import streamlit as st
import pandas as pd
from st_gsheets_connection import GSheetConnection

# अ‍ॅपची मांडणी
st.set_page_config(page_title="Election Tracker 72", layout="wide")

# सुरक्षा (Login)
def check_password():
    if "password_correct" not in st.session_state:
        st.session_state.password_correct = False
    
    if not st.session_state.password_correct:
        pw = st.text_input("पासवर्ड प्रविष्ट करा", type="password")
        if pw == "Pune72@2025":
            st.session_state.password_correct = True
            st.rerun()
        else:
            st.warning("कृपया योग्य पासवर्ड टाका.")
            return False
    return True

if check_password():
    st.title("🗳️ निवडणूक विभाग ७२: काटी-लाखेवाडी")
    
    # Google Sheets शी कनेक्शन
    conn = st.connection("gsheets", type=GSheetConnection)
    df = conn.read(spreadsheet="तुमची_शीट_लिंक_येथे")

    # शोध यंत्रणा
    search = st.text_input("मतदाराचे नाव किंवा बूथ शोधा")
    if search:
        results = df[df['Name'].str.contains(search, case=False) | df['Booth'].str.contains(search, case=False)]
        st.write(results)
        
        # अपडेट करण्याची सोय
        selected_voter = st.selectbox("माहिती अपडेट करण्यासाठी मतदार निवडा", results['Name'].tolist())
        col1, col2 = st.columns(2)
        with col1:
            v_status = st.radio("भेट झाली का?", ["Visited", "Not Visited"])
        with col2:
            s_status = st.selectbox("कौल काय आहे?", ["Supportive", "Neutral", "Opposition"])
            
        if st.button("माहिती जतन करा"):
            # येथे शीटमध्ये डेटा अपडेट होईल
            st.success(f"{selected_voter} यांची माहिती अपडेट झाली!")