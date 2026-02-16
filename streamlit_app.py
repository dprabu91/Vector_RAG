import streamlit as st
from ingest import ingest_profiles
from rag import find_matches
from dotenv import load_dotenv
import os

# Load OpenAI key
load_dotenv()

st.title("💘 Valentine Matchmaker")

# Build vector DB if not exists
if not os.path.exists("vector_db"):
    count = ingest_profiles()
    st.success(f"Loaded {count} profiles into vector DB ✅")

# User input
st.header("Your Profile")
name = st.text_input("Name")
age = st.number_input("Age", min_value=18, max_value=100, value=25)
location = st.text_input("Location")
looking_for = st.selectbox("Looking for", ["Male", "Female"])
interests = st.text_area("Your Interests (comma separated)")

if st.button("Find Matches ❤️"):
    if not all([name, age, location, looking_for, interests]):
        st.error("Please fill all fields!")
    else:
        user = {
            "name": name,
            "age": age,
            "location": location,
            "looking_for": looking_for,
            "interests": interests
        }

        matches = find_matches(user, k=3)

        st.subheader("Top Matches")
        for i, m in enumerate(matches, 1):
            st.markdown(f"**Match {i} — Score: {m['score']:.1f}**")
            st.text(m['profile'])
            st.markdown(f"💬 Explanation: {m['explanation']}")
            st.markdown("---")
