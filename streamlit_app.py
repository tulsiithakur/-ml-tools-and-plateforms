
import streamlit as st
st.set_page_config(
    page_title="Tulsi | ML Portfolio",
    page_icon="💻",
    layout="wide"
)

st.title("👋 Hi, I'm Tulsi!")
st.subheader("BCA 2nd Year Student | AIML Enthusiast")

st.write(
    "Welcome to my personal portfolio! "
    "Explore my education, skills, interests and projects."
)

st.divider()

# About Me
st.header("🙋‍♀️ About Me")

st.write(
    "Hi, I am Tulsi. I am a BCA second-year student "
    "specializing in Artificial Intelligence and Machine Learning (AIML). "
    "I enjoy learning new technologies, exploring Python programming "
    "and building practical projects."
)

st.divider()

# Education
st.header("🎓 Education")

st.write("**Degree:** Bachelor of Computer Applications (BCA)")
st.write("**Year:** Second Year")
st.write("**Specialization:** Artificial Intelligence and Machine Learning")

st.divider()

# Skills
st.header("💻 My Skills")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Programming")
    st.write("- Python")
    st.write("- Java")

with col2:
    st.subheader("Tools & Technologies")
    st.write("- Google Colab")
    st.write("- Jupyter Notebook")
    st.write("- GitHub")
    st.write("- Streamlit")

st.write("**Core Interests:**")
st.write("- Artificial Intelligence")
st.write("- Machine Learning")
st.write("- Data Analysis")
st.write("- NumPy and Pandas")

st.divider()

# Interests
st.header("✨ My Interests")

st.write(
    "- Artificial Intelligence\n"
    "- Machine Learning\n"
    "- Coding and Programming\n"
    "- Technology and Innovation\n"
    "- Learning New Skills"
)

st.divider()

# Projects
st.header("🚀 My Projects")

st.subheader("1. Machine Learning Lab Practicals")
st.write(
    "A collection of my Machine Learning lab practicals "
    "using Python and different ML tools."
)

st.subheader("2. Student Projects")
st.write(
    "Learning and developing practical projects "
    "using Python and programming concepts."
)

st.subheader("3. Streamlit Application")
st.write(
    "My first interactive web application built using Streamlit."
)

st.divider()

# Goals
st.header("🎯 My Goals")

st.write(
    "My goal is to improve my programming skills, "
    "explore Artificial Intelligence technologies "
    "and build real-world projects."
)

st.success("Thank you for visiting my portfolio! ❤️")

st.caption("© 2026 Tulsi | BCA AIML Student")
