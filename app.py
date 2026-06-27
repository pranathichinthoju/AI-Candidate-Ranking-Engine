import streamlit as st
import numpy as np
import faiss
import pickle
import pandas as pd

from src.data_loader import load_candidates
from src.embeddings import generate_embedding
from src.ranking import calculate_score
from src.explainability import generate_reason

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="AI Candidate Discovery Platform",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------------------------
# Custom CSS
# -------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.block-container{
    padding-top:1rem;
}

h1,h2,h3{
    color:white;
}

.metric-container{
    background:#1B2631;
    padding:20px;
    border-radius:15px;
    border:1px solid #2E86C1;
    text-align:center;
}

.metric-container:hover{
    border:1px solid #00E5FF;
}

.rank-card{
    background:#17202A;
    padding:20px;
    border-radius:15px;
    margin-bottom:20px;
}

.ai-card{
    background:#1B2631;
    padding:15px;
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Header
# -------------------------------------------------

st.markdown("""

# 🤖 AI Candidate Discovery Platform

### Semantic Search • FAISS • Explainable AI

Find the best candidates instantly using AI-powered semantic search.

---

""")

# -------------------------------------------------
# Dashboard Metrics
# -------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="👥 Candidates",
        value="100K"
    )

with col2:
    st.metric(
        label="🧠 Embedding",
        value="MiniLM"
    )

with col3:
    st.metric(
        label="🔍 Search Engine",
        value="FAISS"
    )

with col4:
    st.metric(
        label="⚡ Speed",
        value="< 1 sec"
    )

st.markdown("---")

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("⚙️ AI Recruiter Filters")

top_k = st.sidebar.slider(
    "Top Candidates",
    5,
    20,
    10
)

minimum_exp = st.sidebar.slider(
    "Minimum Experience",
    0,
    15,
    5
)

open_to_work = st.sidebar.checkbox(
    "Open To Work Only"
)

show_signals = st.sidebar.checkbox(
    "Show Recruiter Signals",
    value=True
)

show_scores = st.sidebar.checkbox(
    "Show Score Breakdown",
    value=True
)

# -------------------------------------------------
# Job Description
# -------------------------------------------------

st.subheader("📄 Job Description")

jd = st.text_area(

    "Paste Job Description Here",

    height=300,

    placeholder="""
Example:

Senior AI Engineer

Skills:
Python
NLP
FAISS
Vector Database
LoRA
Fine-tuning LLMs

Experience:
5-9 Years

Responsibilities:

Build AI applications

Optimize retrieval systems

Deploy LLM solutions

"""
)

col1, col2 = st.columns([3,1])

with col1:

    st.info(
        "💡 Tip: Paste a complete Job Description for better semantic search."
    )

with col2:

    search = st.button(

        "🚀 Find Best Candidates",

        use_container_width=True

    )

# -------------------------------------------------
# Stop here if button not clicked
# -------------------------------------------------

if not search:
    st.stop()

# -------------------------------------------------
# Validate Input
# -------------------------------------------------

if jd.strip() == "":

    st.warning(

        "Please paste a Job Description."

    )

    st.stop()

# -------------------------------------------------
# Loading
# -------------------------------------------------

with st.spinner(

    "Loading Candidate Database..."

):

    candidates = load_candidates(

        "data/candidates.jsonl"

    )

    embeddings = np.load(

        "models/candidate_embeddings.npy"

    )

    with open(

        "models/candidate_ids.pkl",

        "rb"

    ) as f:

        candidate_ids = pickle.load(f)

    index = faiss.read_index(

        "models/faiss_index.bin"

    )

with st.spinner(

    "Generating AI Embedding..."

):

    jd_embedding = generate_embedding(

        jd

    )

D, I = index.search(

    np.array(

        [jd_embedding]

    ).astype(

        "float32"

    ),

    top_k

)

st.success(

    "✅ AI Ranking Completed Successfully"

)

st.markdown("---")
# =====================================================
# Display Ranked Candidates
# =====================================================

scores_chart = []

st.subheader("🏆 Top AI Recommended Candidates")

for rank, idx in enumerate(I[0], start=1):

    candidate = candidates[idx]

    profile = candidate.get("profile", {})

    # Experience Filter

    if profile.get(
        "years_of_experience",
        0
    ) < minimum_exp:

        continue

    # Open To Work Filter

    if open_to_work:

        if not candidate.get(
            "redrob_signals",
            {}
        ).get(
            "open_to_work_flag",
            False
        ):

            continue

    score = calculate_score(candidate)

    reason = generate_reason(

        candidate,

        score

    )

    scores_chart.append(

        score["final_score"]

    )

    # ----------------------------

    if rank == 1:

        medal = "🥇"

    elif rank == 2:

        medal = "🥈"

    elif rank == 3:

        medal = "🥉"

    else:

        medal = "🏅"

    # ----------------------------

    with st.container():

        st.markdown("""
        <div style="
        background:#17202A;
        padding:20px;
        border-radius:15px;
        border:1px solid #2E86C1;
        margin-bottom:20px;
        ">

        <h2 style="color:white;">🏆 Top AI Recommended Candidates</h2>

        </div>
        """, unsafe_allow_html=True)
        col1, col2 = st.columns(

            [2,1]

        )

        with col1:

            st.markdown(

                f"## {medal} Rank {rank}"

            )

            st.write(

                "👤 **Name:**",

                profile.get(

                    "anonymized_name",

                    "N/A"

                )

            )

            st.write(

                "💼 **Title:**",

                profile.get(

                    "current_title",

                    "N/A"

                )

            )

            st.write(

                "📍 **Location:**",

                profile.get(

                    "location",

                    "N/A"

                )

            )

            st.write(

                "⭐ **Experience:**",

                profile.get(

                    "years_of_experience",

                    0

                ),

                "Years"

            )

            st.write(

                "🏢 **Company:**",

                profile.get(

                    "current_company",

                    "N/A"

                )

            )

        with col2:

            st.metric(

                "🎯 AI Match",

                f"{score['final_score']*100:.1f}%"

            )

            st.progress(

                score["final_score"]

            )

            if score["final_score"] > 0.80:

                st.success(

                    "🌟 Excellent Match"

                )

            elif score["final_score"] > 0.60:

                st.info(

                    "✅ Strong Match"

                )

            else:

                st.warning(

                    "👍 Good Match"

                )

        st.markdown("---")

        st.subheader(

            "🤖 AI Recommendation"

        )

        if len(reason["reasons"]) > 0:

            for item in reason["reasons"]:

                st.success(item)

        else:

            st.info(

                "No AI recommendations available."

            )

        st.subheader(

            "🛠 Candidate Skills"

        )

        skills = [

            skill.get(

                "name",

                ""

            )

            for skill in candidate.get(

                "skills",

                []

            )

        ]

        if skills:

            st.write(

                " | ".join(

                    skills

                )

            )

        else:

            st.write(

                "No skills available."

            )

        if show_scores:

            st.subheader(

                "📊 Score Breakdown"

            )

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(

                "Final",

                score["final_score"]

            )

            c2.metric(

                "Skills",

                score["skill_score"]

            )

            c3.metric(

                "Experience",

                score["experience_score"]

            )

            c4.metric(

                "Signals",

                score["signal_score"]

            )

        if show_signals:

            st.subheader(

                "📈 Recruiter Signals"

            )

            signals = candidate.get(

                "redrob_signals",

                {}

            )

            response = signals.get("recruiter_response_rate", 0)

            try:
                response = float(response)
            except (ValueError, TypeError):
                response = 0

            response = max(0.0, min(response, 1.0))

            st.write("Recruiter Response Rate:", round(response, 2))
            st.progress(response)

            st.write(

                "Recruiter Response Rate:",

                round(

                    signals.get(

                        "recruiter_response_rate",

                        0

                    ),

                    2

                )

            )

            github = signals.get(

                "github_activity_score",

                0

            )

            # Convert safely to float
            try:
                github = float(github)
            except (ValueError, TypeError):
                github = 0

            # Convert to 0-1 scale
            github = github / 100

            # Keep value between 0 and 1
            github = max(
                0.0,
                min(github, 1.0)
            )

            st.write(
                "GitHub Activity Score:",
                signals.get("github_activity_score", 0)
            )

            st.progress(github)

            interview = signals.get("interview_completion_rate", 0)

            try:
                interview = float(interview)
            except (ValueError, TypeError):
                interview = 0

            interview = max(0.0, min(interview, 1.0))

            st.write("Interview Completion Rate:", round(interview, 2))
            st.progress(interview)

            st.write(

                "Interview Completion Rate:",

                round(

                    interview,

                    2

                )

            )

        st.markdown("</div>",

        unsafe_allow_html=True)

        st.markdown("")
        # =====================================================
# Analytics Dashboard
# =====================================================

st.markdown("---")

st.header("📊 AI Hiring Analytics")

candidate_count = len(scores_chart)

if candidate_count > 0:

    average_score = sum(scores_chart) / candidate_count

    excellent = len(
        [x for x in scores_chart if x >= 0.80]
    )

    strong = len(
        [x for x in scores_chart if 0.60 <= x < 0.80]
    )

    good = len(
        [x for x in scores_chart if x < 0.60]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Candidates Ranked",
        candidate_count
    )

    c2.metric(
        "Average Match",
        f"{average_score*100:.1f}%"
    )

    c3.metric(
        "Excellent Matches",
        excellent
    )

    c4.metric(
        "Strong Matches",
        strong
    )

st.markdown("---")

# =====================================================
# Score Distribution
# =====================================================

st.subheader("📈 Match Score Distribution")

chart_data = {
    "Category": [
        "Excellent",
        "Strong",
        "Good"
    ],
    "Candidates": [
        excellent,
        strong,
        good
    ]
}

st.bar_chart(
    data=chart_data,
    x="Category",
    y="Candidates"
)

# =====================================================
# Top Skills
# =====================================================

st.markdown("---")

st.subheader("🛠 Top Skills Found")

skill_counter = {}

for idx in I[0]:

    candidate = candidates[idx]

    for skill in candidate.get(
        "skills",
        []
    ):

        name = skill.get(
            "name",
            ""
        )

        if name == "":
            continue

        if name not in skill_counter:

            skill_counter[name] = 1

        else:

            skill_counter[name] += 1

top_skills = sorted(

    skill_counter.items(),

    key=lambda x: x[1],

    reverse=True

)[:10]

skill_df = {
    "Skill": [],
    "Count": []
}

for skill, count in top_skills:

    skill_df["Skill"].append(skill)

    skill_df["Count"].append(count)

st.bar_chart(

    data=skill_df,

    x="Skill",

    y="Count"

)

# =====================================================
# AI Insights
# =====================================================

st.markdown("---")

st.header("🤖 AI Hiring Insights")

if average_score >= 0.80:

    st.success(
        "Excellent candidate pool detected."
    )

elif average_score >= 0.60:

    st.info(
        "Good candidate pool with strong matches."
    )

else:

    st.warning(
        "Consider broadening the job description."
    )

st.info(
    """
AI Recommendation

• Prioritize candidates with 5-9 years experience.

• Open-to-work candidates usually respond faster.

• FAISS + NLP + LLM skills appear frequently among top matches.

• High recruiter response rate indicates better hiring probability.
"""
)

# =====================================================
# Download Results
# =====================================================

st.markdown("---")

st.header("📥 Export Results")

download_rows = []

rank = 1

for idx in I[0]:

    candidate = candidates[idx]

    score = calculate_score(candidate)

    download_rows.append({

        "Rank": rank,

        "Candidate ID": candidate["candidate_id"],

        "Final Score": score["final_score"],

        "Experience":

        candidate["profile"].get(

            "years_of_experience",

            0

        ),

        "Current Title":

        candidate["profile"].get(

            "current_title",

            ""

        )

    })

    rank += 1

import pandas as pd

df = pd.DataFrame(download_rows)

csv = df.to_csv(index=False)

st.download_button(

    label="⬇ Download Ranking CSV",

    data=csv,

    file_name="candidate_ranking.csv",

    mime="text/csv"

)

# =====================================================
# Footer
# =====================================================

st.markdown("---")

st.markdown(

"""

<div style='text-align:center;'>

<h3>🤖 AI Candidate Ranking Engine</h3>

<p>

Built using

<b>Streamlit • FAISS • Sentence Transformers • Explainable AI</b>

</p>

<p>

🏆 Redrob AI Hackathon 2026

</p>

</div>

""",

unsafe_allow_html=True

)

# =====================================================
# Celebration
# =====================================================

if average_score > 0.80:

    st.balloons()

st.toast(

    "AI Ranking Completed Successfully 🚀",

    icon="🤖"

)
# ===========================================================
# Premium AI Recruiter Dashboard
# ===========================================================

st.markdown("---")

st.header("🏆 AI Recruiter Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("### 🎯 Best Candidate")

    best_candidate = candidates[I[0][0]]

    st.write(
        "**Candidate ID:**",
        best_candidate["candidate_id"]
    )

    st.write(
        "**Experience:**",
        best_candidate["profile"].get(
            "years_of_experience",
            0
        ),
        "Years"
    )

    st.write(
        "**Current Title:**",
        best_candidate["profile"].get(
            "current_title",
            "N/A"
        )
    )

with col2:

    st.info("### 🤖 AI Summary")

    st.write(
        """
✓ Semantic Search Completed

✓ Candidate Ranking Completed

✓ Explainability Generated

✓ Recruiter Signals Evaluated

✓ Ready for Interview
"""
    )

with col3:

    st.warning("### 📈 Hiring Recommendation")

    st.write(
        """
🥇 Interview Top 3 Candidates

🥈 Keep Top 10 in Pipeline

🥉 Reject Low Score Profiles

⭐ AI Confidence : High
"""
    )

st.markdown("---")

# ===========================================================
# Candidate Leaderboard
# ===========================================================

st.header("🥇 Candidate Leaderboard")

leaderboard = []

for rank, idx in enumerate(I[0], start=1):

    candidate = candidates[idx]

    score = calculate_score(candidate)

    leaderboard.append({

        "Rank": rank,

        "Candidate ID": candidate["candidate_id"],

        "Experience":

        candidate["profile"].get(

            "years_of_experience",

            0

        ),

        "Score":

        round(

            score["final_score"],

            4

        )

    })

leaderboard_df = pd.DataFrame(leaderboard)

st.dataframe(

    leaderboard_df,

    use_container_width=True,

    hide_index=True

)

st.markdown("---")

# ===========================================================
# Recruiter Tips
# ===========================================================

st.header("💡 AI Recruiter Tips")

tips = [

    "Prefer candidates with recruiter response rate above 50%.",

    "Open-to-work candidates usually respond faster.",

    "Candidates with FAISS + NLP + LLM skills are highly relevant.",

    "Experience between 5-9 years gives the highest ranking.",

    "Review explainability reasons before scheduling interviews."

]

for tip in tips:

    st.info(tip)

st.markdown("---")

# ===========================================================
# Skill Search
# ===========================================================

st.header("🔍 Search Candidate Skills")

search_skill = st.text_input(

    "Enter Skill (Example: Python)"

)

if search_skill:

    matched = []

    for candidate in candidates:

        skills = [

            skill.get(

                "name",

                ""

            ).lower()

            for skill in candidate.get(

                "skills",

                []

            )

        ]

        if search_skill.lower() in skills:

            matched.append(

                candidate["candidate_id"]

            )

    st.success(

        f"{len(matched)} candidates found"

    )

    st.write(

        matched[:20]

    )

st.markdown("---")

# ===========================================================
# Footer
# ===========================================================

st.markdown("""

<div style="text-align:center">

<h2>🤖 AI Candidate Ranking Engine</h2>

<h4>Redrob AI Hackathon 2026</h4>

<p>

Semantic Search • FAISS • Explainable AI • Streamlit

</p>

</div>

""",

unsafe_allow_html=True

)

st.toast(

    "Welcome Recruiter! AI is Ready 🚀",

    icon="🤖"

)