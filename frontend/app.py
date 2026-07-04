import requests
import streamlit as st

st.set_page_config(page_title="AI Network Change Risk Advisor", page_icon="🛜", layout="centered")

st.title("AI Network Change Risk Advisor")
st.caption("Assess change requests with a simple, professional workflow.")

with st.form("change_analysis_form"):
    change_title = st.text_input("Change Title")
    change_description = st.text_area("Change Description", height=120)
    affected_service = st.text_input("Affected Service")
    change_type = st.text_input("Change Type")

    submitted = st.form_submit_button("Analyze Change", use_container_width=True)

if submitted:
    if not all([change_title, change_description, affected_service, change_type]):
        st.warning("Please complete all fields before submitting.")
    else:
        with st.spinner("Analyzing change request..."):
            response = requests.post(
                "http://localhost:8000/analyze-change",
                json={
                    "change_title": change_title,
                    "change_description": change_description,
                    "affected_service": affected_service,
                    "change_type": change_type,
                },
                timeout=10,
            )

        if response.ok:
            payload = response.json()
            st.success("Analysis completed")
            st.metric("Risk Score", payload.get("risk_score", "-"))
            st.metric("Risk Level", payload.get("risk_level", "-"))
            st.write("**Summary**")
            st.write(payload.get("summary", "-"))
            st.write("**Full JSON Response**")
            st.json(payload)
        else:
            st.error("The backend request failed.")
            st.write(response.text)
