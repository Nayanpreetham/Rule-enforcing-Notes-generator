import streamlit as st
import requests
import os
from services.ml_service import ml_service

st.title("🚀 Rule-Enforcing Notes Generator")

# Sidebar for current rules
st.sidebar.header("Current Rules")
if os.path.exists("memory/rules.txt"):
    with open("memory/rules.txt") as f:
        rules = f.read()
    st.sidebar.text(rules)

tab1, tab2, tab3 = st.tabs(["📤 Upload", "✍️ Generate Notes", "💬 Feedback"])

with tab1:
    uploaded_file = st.file_uploader("Upload document (.txt, .pdf)", type=['txt', 'pdf'])
    if uploaded_file:
        file_path = f"data/documents/{uploaded_file.name}"
        os.makedirs("data/documents", exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success("Uploaded!")
        if st.button("Process"):
            ml_service.get_orchestrator().add_document(file_path)
            st.balloons()

with tab2:
    query = st.text_area("Query")
    if st.button("Generate Notes") and query:
        with st.spinner("Generating..."):
            notes = ml_service.get_orchestrator().generate_notes(query)
            st.markdown(notes)

with tab3:
    feedback = st.text_area("Feedback")
    if st.button("Submit Feedback"):
        ml_service.get_orchestrator().add_feedback(feedback)
        st.success("Feedback processed!")

st.caption("Fully local, offline-capable. Models cached.")

