import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(


    page_title="EduPulse | Institutional Intelligence",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1450px;}
[data-testid="stMetric"] {
    background: linear-gradient(135deg,#f8fafc,#eef4ff);
    border: 1px solid #e2e8f0;
    padding: 16px;
    border-radius: 14px;
}
[data-testid="stMetricValue"] {color:#172554;font-weight:750;}
.stTabs [data-baseweb="tab"] {padding:12px 18px;}
.stButton button,.stDownloadButton button {border-radius:9px;font-weight:600;}
[data-testid="stFileUploader"] {border:1px dashed #94a3b8;border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.title("🎓 EduPulse | Institutional Intelligence")
st.caption("A decision-support workspace for student success and institutional planning.")

with st.sidebar:
    st.header("Institution Workspace")
    institution = st.text_input("Institution name", "My Institution")
    institution_type = st.selectbox("Institution type", ["School", "College", "University"])
    academic_unit = st.text_input("Class / Department / Course", "General")
    academic_period = st.text_input("Academic year / Semester", "2026–27")
    st.divider()
    attendance_target = st.slider("Minimum attendance target (%)", 50, 100, 75)
    score_target = st.slider("Minimum academic score (%)", 30, 100, 50)
    assignment_target = st.slider("Assignment completion target (%)", 30, 100, 80)

st.subheader("Institutional command centre")
st.write(f"**{institution}** · {institution_type} · {academic_unit} · {academic_period}")

overview, intake, students, interventions, simulator, reports = st.tabs([
    "Executive Overview",
    "Data Intake",
    "Student Intelligence",
    "Intervention Planner",
    "What-if Simulator",
    "Institutional Reports"
])

with intake:
    st.header("Bring your institution's data")
    st.write("Upload your existing student records. Data is processed in memory and is not written to disk.")

    uploaded = st.file_uploader("Upload student CSV", type=["csv"])

    if uploaded:
        try:
            raw = pd.read_csv(uploaded)
            st.session_state["institution_data"] = raw
            st.success(f"Loaded {len(raw)} student records.")
            st.dataframe(raw.head(15), width="stretch")
        except Exception as e:
            st.error(f"Unable to read CSV: {e}")

    st.divider()
    st.subheader("Or enter cohort statistics manually")
    with st.form("manual_cohort"):
        a, b, c = st.columns(3)
        total = a.number_input("Total students", 1, 100000, 100)
        avg_attendance = b.number_input("Average attendance (%)", 0.0, 100.0, 78.0)
        avg_score = c.number_input("Average assessment score (%)", 0.0, 100.0, 65.0)

        d, e, f = st.columns(3)
        assignment_completion = d.number_input("Assignment completion (%)", 0.0, 100.0, 75.0)
        at_risk = e.number_input("Students already identified as needing support", 0, 100000, 10)
        pass_rate = f.number_input("Current pass rate (%)", 0.0, 100.0, 80.0)

        submitted = st.form_submit_button("Save cohort profile", type="primary")

        if submitted:
            st.session_state["cohort"] = {
                "total": total,
                "attendance": avg_attendance,
                "score": avg_score,
                "assignments": assignment_completion,
                "at_risk": at_risk,
                "pass_rate": pass_rate
            }
            st.success("Cohort profile saved for this session.")

    st.download_button(
        "Download CSV template",
        pd.DataFrame({
            "student_id": ["S001", "S002"],
            "attendance_pct": [65, 92],
            "assessment_score": [42, 85],
            "assignment_completion_pct": [50, 100],
            "study_hours_weekly": [3, 8],
            "class_or_department": ["A", "A"]
        }).to_csv(index=False),
        "institution_student_template.csv",
        "text/csv"
    )

def prepare_student_data():
    if "institution_data" not in st.session_state:
        return None

    df = st.session_state["institution_data"].copy()
    st.subheader("Map your institution's columns")

    numeric = df.select_dtypes(include=np.number).columns.tolist()
    if not numeric:
        st.warning("Your CSV needs numeric attendance, assessment or assignment fields.")
        return None

    options = ["Not available"] + numeric
    c1, c2, c3 = st.columns(3)

    attendance_col = c1.selectbox("Attendance column", options, index=0)
    score_col = c2.selectbox("Assessment score column", options, index=0)
    assignment_col = c3.selectbox("Assignment completion column", options, index=0)

    result = pd.DataFrame(index=df.index)
    result["Student"] = df.iloc[:, 0].astype(str)

    for output, source in [
        ("Attendance", attendance_col),
        ("Score", score_col),
        ("Assignments", assignment_col)
    ]:
        if source != "Not available":
            result[output] = pd.to_numeric(df[source], errors="coerce")

    available = [c for c in ["Attendance", "Score", "Assignments"] if c in result]

    if not available:
        st.warning("Map at least one numeric academic indicator.")
        return None

    for c in available:
        result[c] = result[c].clip(0, 100)

    return result

def analyse(df):
    attendance = df.get("Attendance", pd.Series(np.nan, index=df.index))
    score = df.get("Score", pd.Series(np.nan, index=df.index))
    assignments = df.get("Assignments", pd.Series(np.nan, index=df.index))

    reasons = []
    risk = []

    for i in df.index:
        flags = []
        if pd.notna(attendance.loc[i]) and attendance.loc[i] < attendance_target:
            flags.append("Low attendance")
        if pd.notna(score.loc[i]) and score.loc[i] < score_target:
            flags.append("Low assessment score")
        if pd.notna(assignments.loc[i]) and assignments.loc[i] < assignment_target:
            flags.append("Incomplete assignments")

        reasons.append(", ".join(flags) if flags else "No configured threshold breached")
        risk.append("High support priority" if len(flags) >= 2 else
                    "Needs attention" if len(flags) == 1 else "On track")

    result = df.copy()
    result["Support indicators"] = reasons
    result["Support priority"] = risk
    return result

with students:
    st.header("Student-level support intelligence")
    st.write("Upload records in Data Intake, then map the columns below.")

    if "institution_data" in st.session_state:
        mapped = prepare_student_data()
        if mapped is not None:
            analysed = analyse(mapped)
            st.session_state["analysed"] = analysed

            st.dataframe(analysed, width="stretch")
            st.plotly_chart(
                px.histogram(analysed, x="Support priority", color="Support priority",
                             title="Student support distribution"),
                width="stretch"
            )
    else:
        st.info("Upload your student CSV in the Data Intake tab to activate this module.")

with overview:
    st.header("Institutional performance overview")

    cohort = st.session_state.get("cohort")
    analysed = st.session_state.get("analysed")

    if cohort:
        a, b, c, d = st.columns(4)
        a.metric("Enrolled students", f"{cohort['total']:,}")
        b.metric("Average attendance", f"{cohort['attendance']:.1f}%")
        c.metric("Average score", f"{cohort['score']:.1f}%")
        d.metric("Pass rate", f"{cohort['pass_rate']:.1f}%")

        problems = []
        if cohort["attendance"] < attendance_target:
            problems.append("Attendance is below the institutional target.")
        if cohort["score"] < score_target:
            problems.append("Academic performance is below the institutional target.")
        if cohort["assignments"] < assignment_target:
            problems.append("Assignment completion needs improvement.")

        if problems:
            st.error("Institutional attention required")
            for p in problems:
                st.write("•", p)
        else:
            st.success("All configured cohort averages meet their targets.")

    elif analysed is not None:
        st.metric("Student records analysed", len(analysed))
        st.dataframe(analysed["Support priority"].value_counts().rename("Students"))
    else:
        st.info("Enter cohort statistics or upload student records to generate your overview.")

with interventions:
    st.header("Intervention and action planner")

    if "analysed" in st.session_state:
        data = st.session_state["analysed"]
        priority = data[data["Support priority"] != "On track"]

        st.metric("Students requiring attention", len(priority))
        st.dataframe(priority, width="stretch")

        st.subheader("Recommended institutional actions")
        recommendations = {
            "Low attendance": "Contact the student, identify attendance barriers, and arrange faculty or mentor follow-up.",
            "Low assessment score": "Arrange remedial sessions, diagnostic assessments and subject-specific mentoring.",
            "Incomplete assignments": "Create a submission recovery plan with faculty checkpoints and deadlines."
        }

        for _, row in priority.iterrows():
            st.markdown(f"**{row['Student']} — {row['Support priority']}**")
            for reason in row["Support indicators"].split(", "):
                if reason in recommendations:
                    st.write("•", recommendations[reason])

        st.download_button(
            "Export intervention list",
            priority.to_csv(index=False),
            "student_intervention_plan.csv",
            "text/csv"
        )
    else:
        st.info("Upload and map student records to generate individual intervention recommendations.")

    st.subheader("Institution-wide action planning")
    action = st.selectbox("Select institutional challenge", [
        "Low attendance",
        "Poor academic performance",
        "Low assignment completion",
        "High student support demand"
    ])

    if action == "Low attendance":
        st.write("Suggested response: attendance monitoring, mentor outreach, barrier assessment and weekly follow-up.")
    elif action == "Poor academic performance":
        st.write("Suggested response: diagnostic testing, remedial classes, peer learning and progress reviews.")
    elif action == "Low assignment completion":
        st.write("Suggested response: assignment calendar, milestone reminders and faculty progress checkpoints.")
    else:
        st.write("Suggested response: prioritize mentor capacity, categorize support needs and review intervention outcomes.")

with simulator:
    st.header("Academic improvement scenario simulator")
    st.write("Explore hypothetical cohort improvements. These are scenario calculations, not causal predictions.")

    cohort = st.session_state.get("cohort")

    if cohort:
        st.metric("Current average score", f"{cohort['score']:.1f}%")

        attendance_gain = st.slider("Hypothetical attendance improvement", 0, 30, 5)
        score_gain = st.slider("Hypothetical assessment improvement", 0, 30, 5)
        assignment_gain = st.slider("Hypothetical assignment improvement", 0, 30, 5)

        st.subheader("Scenario results")
        x, y, z = st.columns(3)
        x.metric("Scenario attendance", f"{min(100,cohort['attendance']+attendance_gain):.1f}%")
        y.metric("Scenario assessment", f"{min(100,cohort['score']+score_gain):.1f}%")
        z.metric("Scenario assignment completion", f"{min(100,cohort['assignments']+assignment_gain):.1f}%")

        st.info("Adjustments are hypothetical inputs. The simulator does not claim that changing one indicator automatically causes a score improvement.")
    else:
        st.info("Enter cohort statistics first to activate scenario simulation.")

with reports:
    st.header("Institutional reporting centre")

    if "analysed" in st.session_state:
        data = st.session_state["analysed"]
        st.subheader("Student support summary")
        st.dataframe(data["Support priority"].value_counts().rename("Student count"))
        st.download_button(
            "Download institutional student report",
            data.to_csv(index=False),
            "institutional_student_report.csv",
            "text/csv"
        )

    if st.session_state.get("cohort"):
        st.download_button(
            "Download cohort profile",
            pd.DataFrame([st.session_state["cohort"]]).to_csv(index=False),
            "cohort_profile.csv",
            "text/csv"
        )

    st.caption(f"Prepared for {institution} · {academic_unit} · {academic_period}")

st.divider()
st.caption("EduPulse | Decision-support prototype. Human review is required before student interventions. Uploaded records are processed in memory and are not persisted by this application.")
