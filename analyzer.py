
from datetime import datetime


def analyze_skill_performance(assessments):

    skill_history = {}

    # Group assessment records by skill
    for record in assessments:

        skill_name = record["skill_name"]

        if skill_name not in skill_history:
            skill_history[skill_name] = []

        skill_history[skill_name].append({
            "score": float(record["score"]),
            "date": datetime.fromisoformat(
                str(record["assessment_date"])
            )
        })

    results = []

    # Analyze each skill
    for skill_name, records in skill_history.items():

        records.sort(key=lambda item: item["date"])

        latest = records[-1]
        latest_score = latest["score"]

        days_since_assessment = (
            datetime.now() - latest["date"]
        ).days

        previous_score = None
        change = None

        if len(records) >= 2:

            previous_score = records[-2]["score"]

            change = latest_score - previous_score

        # Calculate priority points
        priority_points = 0
        reasons = []

        # Factor 1: Performance decline
        if change is not None:

            if change <= -15:
                priority_points += 3
                reasons.append("Significant performance decline")

            elif change <= -10:
                priority_points += 2
                reasons.append("Performance has declined")

        # Factor 2: Current proficiency
        if latest_score < 50:
            priority_points += 2
            reasons.append("Low latest assessment score")

        elif latest_score < 70:
            priority_points += 1
            reasons.append("Moderate latest assessment score")

        # Factor 3: Time since last assessment
        if days_since_assessment >= 30:
            priority_points += 2
            reasons.append("Not assessed for 30 or more days")

        elif days_since_assessment >= 14:
            priority_points += 1
            reasons.append("Not assessed recently")

        # Assign revision priority
        if priority_points >= 4:
            priority = "High"

        elif priority_points >= 2:
            priority = "Medium"

        else:
            priority = "Low"

        # Determine performance status
        if change is None:
            status = "Need More Data"

        elif change <= -10:
            status = "Declining"

        elif change >= 10:
            status = "Improving"

        else:
            status = "Stable"

        if not reasons:
            reasons.append("No immediate revision warning")

        # Generate recommendation
        if priority == "High":
            recommendation = (
                "Prioritize revision and complete a practice assessment."
            )

        elif priority == "Medium":
            recommendation = (
                "Schedule revision and monitor your next assessment."
            )

        else:
            recommendation = (
                "Continue regular practice and periodic assessments."
            )

        results.append({

            "Skill": skill_name,

            "Previous Score": previous_score,

            "Latest Score": latest_score,

            "Change": change,

            "Days Since Assessment": days_since_assessment,

            "Status": status,

            "Priority": priority,

            "Reasons": ", ".join(reasons),

            "Recommendation": recommendation

        })

    return results
