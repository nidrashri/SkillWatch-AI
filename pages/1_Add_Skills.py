
import streamlit as st

from database import add_skill, get_all_skills

st.set_page_config(
    page_title="Add Skills | SkillWatch AI",
    page_icon="🧠",
    layout="wide"
)

st.title("➕ Add Your Technical Skills")

st.write(
    "Build your personal skill library. "
    "Add the technical skills you want to monitor."
)

st.divider()

# Skill registration form
st.subheader("Register a New Skill")

with st.form("add_skill_form"):

    skill_name = st.text_input(
        "Skill Name",
        placeholder="Example: Python, Java, SQL"
    )

    category = st.selectbox(
        "Select Category",
        [
            "Programming",
            "Database",
            "Web Development",
            "AI / Machine Learning",
            "Data Science",
            "Cybersecurity",
            "Cloud Computing",
            "Other"
        ]
    )

    submitted = st.form_submit_button(
        "Add Skill",
        use_container_width=True
    )

    if submitted:

        if not skill_name.strip():
            st.error("Please enter a skill name.")

        else:
            success = add_skill(
                skill_name.strip(),
                category
            )

            if success:
                st.success(
                    f"{skill_name.strip()} added successfully!"
                )
                st.rerun()

            else:
                st.warning(
                    "This skill already exists. "
                    "Please add a different skill."
                )


st.divider()

# Display registered skills
st.subheader("📚 Your Registered Skills")

skills = get_all_skills()

if skills:

    for skill in skills:

        col1, col2 = st.columns([3, 2])

        with col1:
            st.write(f"**{skill['skill_name']}**")

        with col2:
            st.caption(skill["category"])

else:
    st.info("No skills added yet. Start by adding your first skill!")

st.divider()

st.caption("SkillWatch AI | Your personal skill tracking platform")
