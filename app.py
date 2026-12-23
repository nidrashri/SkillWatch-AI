
import streamlit as st
import pandas as pd

from database import (
    initialize_database,
    get_all_skills,
    get_all_assessments
)

st.set_page_config(
    page_title="SkillWatch AI",
    page_icon="🎯",
    layout="wide"
)

initialize_database()

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #0B1020;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F8FAFC;
}

[data-testid="stMetric"] {
    background: #172033;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #29364F;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("🎯 SkillWatch AI")
st.caption("Your personal skill intelligence and early-warning dashboard.")

st.divider()

# ---------- DATA ----------
skills = get_all_skills()
assessments = get_all_assessments()

total_skills = len(skills)
total_assessments = len(assessments)

if assessments:
    scores = [float(row["score"]) for row in assessments]
    average_score = sum(scores) / len(scores)
else:
    average_score = 0

# ---------- METRICS ----------
st.subheader("📊 Your Learning Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Skills Tracked", total_skills)

with col2:
    st.metric("Assessments Completed", total_assessments)

with col3:
    st.metric("Average Performance", f"{average_score:.1f}%")

st.divider()

# ---------- SKILLS ----------
st.subheader("🧠 Your Skills")

if skills:
    skill_data = []

    for skill in skills:
        skill_data.append({
            "Skill": skill["skill_name"],
            "Category": skill["category"]
        })

    st.dataframe(
        pd.DataFrame(skill_data),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No skills added yet. Start by adding your first skill.")

st.divider()

# ---------- RECENT ACTIVITY ----------
st.subheader("📝 Recent Assessment Activity")

if assessments:
    recent_data = []

    for row in assessments[-5:]:
        recent_data.append({
            "Skill": row["skill_name"],
            "Score": f"{row['score']}%",
            "Date": row["assessment_date"]
        })

    st.dataframe(
        pd.DataFrame(recent_data[::-1]),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Your assessment activity will appear here.")

st.divider()

st.caption("SkillWatch AI | Understand your progress. Improve with purpose.")
