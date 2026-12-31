
import streamlit as st
import string

# Page configuration
st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔐",
    layout="centered"
)

# Application heading
st.title("🔐 Password Strength Checker")

st.write(
    "Check the strength of a sample password."
)

st.info(
    "Use a dummy password for testing. "
    "Do not enter your real password."
)

# Password input
password = st.text_input(
    "Enter a sample password:",
    type="password",
    placeholder="Enter a dummy password"
)

# Check button
if st.button("Check Password"):

    if not password:
        st.warning("Please enter a sample password.")

    else:
        score = 0
        feedback = []

        # Check password length
        if len(password) >= 8:
            score += 1
        else:
            feedback.append(
                "Use at least 8 characters."
            )

        # Check uppercase letter
        if any(char.isupper() for char in password):
            score += 1
        else:
            feedback.append(
                "Add an uppercase letter."
            )

        # Check lowercase letter
        if any(char.islower() for char in password):
            score += 1
        else:
            feedback.append(
                "Add a lowercase letter."
            )

        # Check number
        if any(char.isdigit() for char in password):
            score += 1
        else:
            feedback.append(
                "Add a number."
            )

        # Check special character
        if any(char in string.punctuation for char in password):
            score += 1
        else:
            feedback.append(
                "Add a special character."
            )

        # Display results
        st.subheader("Password Analysis")

        st.progress(score / 5)

        st.write("Score:", score, "/ 5")

        if score == 5:
            st.success("Strong sample password!")
        elif score >= 3:
            st.warning("Moderate sample password.")
        else:
            st.error("Weak sample password.")

        # Display suggestions
        if feedback:
            st.subheader("Suggestions")

            for suggestion in feedback:
                st.write("- " + suggestion)

        else:
            st.success(
                "All five checks passed!"
            )

st.caption(
    "Educational demonstration only. "
    "This is not a complete password security audit."
)
