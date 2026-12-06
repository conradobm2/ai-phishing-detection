import streamlit as st
import re

st.set_page_config(page_title="Phishing Detection")

st.title("Phishing Detection Assistant")
st.write("Analyze suspicious emails and identify security risks.")

email = st.text_area("Enter suspicious email content:")

def analyze_email(text):
    indicators = {
        "urgent": "Urgency or pressure",
        "verify your account": "Account verification request",
        "password": "Possible credential request",
        "click here": "Suspicious link instruction",
        "suspended": "Account suspension threat",
        "gift card": "Possible financial scam",
        "immediately": "Pressure tactic"
    }

    findings = []

    for keyword, reason in indicators.items():
        if keyword in text.lower():
            findings.append(reason)

    if re.search(r"https?://\S+", text):
        findings.append("Contains a URL requiring verification")

    return findings

if st.button("Analyze Email"):
    if not email.strip():
        st.warning("Please enter an email.")
    else:
        findings = analyze_email(email)

        if len(findings) >= 3:
            st.error("High Risk")
        elif findings:
            st.warning("Potential Risk")
        else:
            st.success("No known indicators detected")

        for finding in findings:
            st.write("- " + finding)

        st.subheader("Security Recommendations")
        st.write("Verify the sender independently.")
        st.write("Do not open suspicious links.")
        st.write("Report suspicious emails to IT security.")
        st.caption("This tool cannot guarantee email safety.")
