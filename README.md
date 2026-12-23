#  SkillWatch AI
### Early Warning System for Skill Decay

**SkillWatch AI** is a Python-based skill intelligence dashboard that helps learners track their skills, monitor assessment performance, and identify potential skill decline.

##  Problem Statement
People learn many technical skills but often forget or lose proficiency when they don't practice regularly. Most learning platforms track progress but don't actively highlight potential skill decay.

##  Key Features
- Add and manage technical skills.
- Record skill assessment scores.
- Track performance over time.
- Identify declining, improving, and stable skills.
- Calculate revision priority.
- Generate personalized revision recommendations.
- Visualize learning analytics.

##  Tech Stack
- Python
- Streamlit
- SQLite
- Pandas
- Plotly

##  How It Works
1. Users add their technical skills.
2. Users record assessment scores.
3. The system analyzes recent performance.
4. A priority score highlights skills needing attention.
5. The dashboard displays insights and recommendations.

##  Project Structure
```text
Skill-Decay-Early-Warning-System/
├── assets/
├── data/
├── pages/
│   ├── 1_Add_Skills.py
│   ├── 2_Assessments.py
│   └── 3_Analytics.py
├── analyzer.py
├── app.py
├── database.py
├── README.md
└── requirements.txt
```

## Installation and Setup

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Skill-Decay-Early-Warning-System

python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

##  Future Improvements
- AI-powered personalized revision plans.
- Predictive skill-decay analysis.
- Learning habit tracking.
- Smart notifications.
- Exportable performance reports.

##  Developer
Built as a portfolio project to explore learning analytics, data visualization, and intelligent decision-support systems.


## Application Preview

### 1. Add Skills
![Add Skills](assets/add-skills.png)

### 2. Assessments
![Assessments](assets/assessments.png)

### 3. Analytics Dashboard
![Analytics Overview](assets/analytics1.png)

### 4. Analytics Performance
![Analytics Performance](assets/analytics2.png)

### 5. Detailed Skill Report
![Detailed Skill Report](assets/analytics3.png)
