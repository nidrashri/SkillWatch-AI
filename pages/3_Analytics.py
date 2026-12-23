
import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_all_assessments
from analyzer import analyze_skill_performance

st.set_page_config(
    page_title="Analytics | SkillWatch AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Skill Performance Analytics")

st.write(
    "Understand your technical skill development "
    "through assessment history and performance analysis."
)

st.divider()

# Retrieve assessment history
assessments = get_all_assessments()

if not assessments:

    st.info(
        "No assessment data available. "
        "Complete assessments to unlock analytics."
    )

else:

    # Convert database records into a DataFrame
    df = pd.DataFrame([
        dict(record) for record in assessments
    ])

    # Convert dates into datetime values
    df["assessment_date"] = pd.to_datetime(
        df["assessment_date"]
    )

    # Sort assessment records
    df = df.sort_values(
        ["assessment_date", "id"]
    )

    # Run performance analysis
    analysis = analyze_skill_performance(
        df.to_dict("records")
    )

    analysis_df = pd.DataFrame(analysis)

    # Dashboard metrics
    total_assessments = len(df)
    total_skills = df["skill_name"].nunique()
    average_score = df["score"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Skills Tracked", total_skills)

    col2.metric(
        "Total Assessments",
        total_assessments
    )

    col3.metric(
        "Average Score",
        f"{average_score:.1f}%"
    )

    st.divider()

    # Performance trend chart
    st.subheader("📈 Performance Over Time")

    fig = px.line(
        df,
        x="assessment_date",
        y="score",
        color="skill_name",
        markers=True,
        title="Assessment Score History",
        labels={
            "assessment_date": "Assessment Date",
            "score": "Score (%)",
            "skill_name": "Technical Skill"
        }
    )

    fig.update_yaxes(range=[0, 100])

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Skill performance analysis
    st.subheader("🧠 Early Warning Analysis")

    st.write(
        "Performance changes based on your two latest assessments."
    )

    for result in analysis:

        with st.container(border=True):

            st.subheader(result["Skill"])

            st.write(
                f"**Status:** {result['Status']}"
            )

            st.write(
                f"**Latest Score:** {result['Latest Score']}%"
            )

            st.write(
                f"**Revision Priority:** {result['Priority']}"
            )

            st.write(
                 f"**Days Since Last Assessment:** "
                 f"{result['Days Since Assessment']}"
            )

            st.write(
                f"**Reason:** {result['Reasons']}"
            )

            if result["Change"] is not None:

                st.write(
                    f"**Score Change:** {result['Change']:+.1f} percentage points"
                )

            st.info(result["Recommendation"])

    st.divider()

    # Detailed analysis table
    st.subheader("📋 Detailed Skill Report")

    st.dataframe(
        analysis_df,
        use_container_width=True,
        hide_index=True
    )

st.divider()

st.caption(
    "SkillWatch AI | Understand your progress through data."
)
