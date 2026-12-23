
import streamlit as st

from database import (
    get_all_skills,
    add_assessment,
    get_all_assessments
)

st.set_page_config(
    page_title="Assessments | SkillWatch AI",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Skill Assessments")

st.write(
    "Record your knowledge assessment scores "
    "to monitor changes in your technical skills."
)

st.divider()

# Retrieve registered skills
skills = get_all_skills()

if not skills:

    st.warning(
        "You haven't registered any skills yet. "
        "Please visit the Add Skills page first."
    )

else:

    st.subheader("Record a New Assessment")

    # Create a dictionary for skill selection
    skill_options = {
        skill["skill_name"]: skill["id"]
        for skill in skills
    }

    with st.form("assessment_form"):

        selected_skill = st.selectbox(
            "Select Technical Skill",
            list(skill_options.keys())
        )

        score = st.slider(
            "Assessment Score (%)",
            min_value=0,
            max_value=100,
            value=50
        )

        notes = st.text_area(
            "Assessment Notes",
            placeholder="What topics did you find difficult?"
        )

        submitted = st.form_submit_button(
            "Save Assessment",
            use_container_width=True
        )

        if submitted:

            skill_id = skill_options[selected_skill]

            add_assessment(
                skill_id,
                score,
                notes
            )

            st.success(
                f"Assessment for {selected_skill} saved successfully!"
            )

            st.rerun()


st.divider()

# Display assessment history
st.subheader("📚 Your Assessment History")

assessments = get_all_assessments()

if assessments:

    for record in reversed(assessments):

        with st.expander(
            f"{record['skill_name']} — {record['score']}%"
        ):

            st.write(
                f"**Date:** {record['assessment_date']}"
            )

            st.write(
                f"**Score:** {record['score']}%"
            )

            st.write(
                f"**Notes:** {record['notes'] or 'No notes added'}"
            )

else:

    st.info(
        "No assessments recorded yet. "
        "Complete your first assessment!"
    )

st.divider()

st.caption(
    "SkillWatch AI | Measure your knowledge over time."
)
