import streamlit as st
import string
st.title("🔐 Password Strength Checker")
st.write("Check the strength of a sample password.")
password = st.text_input(
    "Enter a sample password:",
    type="password"
)
if st.button("Check Password"):
    score = 0
    feedback = []
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add an uppercase letter.")
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add a lowercase letter.")
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add a number.")
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add a special character.")
    if score == 5:
        st.success("Strong sample password!")
    elif score >= 3:
        st.warning("Moderate sample password.")
    else:
        st.error("Weak sample password.")
    st.write("Score:", score, "/ 5")
    if feedback:
        st.write("Suggestions:")
        for item in feedback:
            st.write("- " + item)