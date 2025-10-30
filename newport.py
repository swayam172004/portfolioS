# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 20:40:45 2025

@author: swaya
"""

# -*- coding: utf-8 -*-
import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Swayam Sikarwar | Portfolio", page_icon="✨", layout="wide")

# -------------------- SIDEBAR NAVIGATION --------------------
st.sidebar.title("📂 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "About", "Projects", "Contact"]
)

st.sidebar.markdown("---")
st.sidebar.write("© 2025 Swayam Sikarwar")

# -------------------- HOME PAGE --------------------
if page == "Home":
    st.title("👋 Welcome to My Portfolio")
    st.write(
        """
        Hi! I'm **Swayam Sikarwar**, a Data Science enthusiast and aspiring researcher.  
        Explore my skills, projects, and journey in tech below!
        """
    )
    st.info("Use the sidebar on the left to navigate between pages.")

# -------------------- ABOUT PAGE --------------------
elif page == "About":
    st.title("👨‍💻 About Me")
    st.write(
        """
        I'm **Swayam Sikarwar**, passionate about **Data Science**, **Machine Learning**, and **Web Development**.  
        I love exploring data, creating visualizations, and building AI-powered apps.
        """
    )
    st.subheader("Skills")
    skills = [
        "Python", "Streamlit", "Machine Learning", "Data Science",
        "Power BI", "SQL", "Git"
    ]
    st.write(", ".join(skills))

# -------------------- PROJECTS PAGE --------------------
elif page == "Projects":
    st.title("🚀 My Projects")
    st.write("Here are some of my featured projects:")

    projects = {
        "🎬 Movie Success Predictor":
            "A machine learning app that predicts the success of a movie based on its features.",
        "💰 Product Price Estimator":
            "An AI-based estimator for predicting new product prices.",
        "📊 Power BI: Sales Dashboard":
            "Interactive Power BI visualization showing company sales trends.",
        "🛒 E-commerce Dashboard":
            "Power BI dashboard for analyzing online sales performance.",
    }

    for title, desc in projects.items():
        with st.expander(title):
            st.write(desc)

# -------------------- CONTACT PAGE --------------------
elif page == "Contact":
    st.title("📬 Contact Me")
    st.write("Feel free to reach out by filling the form below 👇")

    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message")
        submitted = st.form_submit_button("Send Message")

        if submitted:
            if not name or not email or not message:
                st.error("⚠️ Please fill out all fields before sending.")
            else:
                st.success("✅ Thank you! Your message has been sent successfully.")

    st.markdown("---")
    st.write("📧 Email: swayamsikharwar@gmail.com")
