<div align="center">

# 🎓 EduPulse
### Institutional Student Success & Decision Intelligence

**Transform academic data into actionable insights, structured interventions and better institutional decisions.**

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-scikit--learn-orange)
![Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

</div>

---

## 📸 Dashboard Preview

![EduPulse Dashboard](assets/dashboard.png)

---

## 🎯 The Problem

Educational institutions collect large amounts of student information, including attendance, assessment results and assignment completion.

However, this information is often scattered across spreadsheets and disconnected reporting systems.

This creates challenges:

- Identifying students who may need academic support.
- Detecting attendance and assignment-completion problems.
- Prioritising faculty and mentor interventions.
- Understanding institutional performance.
- Evaluating potential academic improvement strategies.

**EduPulse addresses these challenges through a unified institutional intelligence workspace.**

## 💡 Our Solution

EduPulse is an interactive decision-support platform designed for schools, colleges and universities.

Institutions can upload their own student datasets, configure academic thresholds, identify support needs, explore improvement scenarios and generate reports.

## 🚀 Core Features

| Module | Capabilities |
|---|---|
| 🏫 Institution Workspace | Institution profile, academic unit, semester and configurable targets |
| 📂 Data Intake | CSV upload, manual cohort entry and downloadable data template |
| 🎓 Student Intelligence | Attendance, assessment and assignment-based support indicators |
| 🚨 Risk Identification | Transparent priority classification based on institutional thresholds |
| 🤝 Intervention Planner | Practical recommendations for faculty and mentors |
| 📊 What-if Simulator | Explore hypothetical improvements in academic indicators |
| 📈 Institutional Analytics | Performance summaries and interactive visualisations |
| 📑 Reporting Centre | Downloadable student and institutional CSV reports |
| 🧠 ML Laboratory | Multiple regression models and cross-validation benchmarking |

## ⚙️ How It Works

1. **Configure:** Enter institution details and academic performance targets.
2. **Import:** Upload an existing student CSV or enter cohort statistics.
3. **Map:** Connect dataset columns to attendance, assessment and assignment indicators.
4. **Analyse:** Identify records breaching configured institutional thresholds.
5. **Prioritise:** Review support categories and the underlying indicators.
6. **Intervene:** Explore suggested academic support actions.
7. **Evaluate:** Simulate hypothetical improvements and export reports.

## 📋 Supported Data Format

Example student dataset:

| student_id | attendance_pct | assessment_score | assignment_completion_pct | class_or_department |
|---|---:|---:|---:|---|
| S001 | 65 | 42 | 50 | A |
| S002 | 92 | 85 | 100 | A |
| S003 | 58 | 38 | 45 | B |

The application allows users to map available numeric columns after uploading their CSV.

## 🚨 Transparent Student Support Logic

EduPulse uses configurable threshold-based indicators.

- Low attendance: below the configured attendance target.
- Low assessment performance: below the configured score target.
- Incomplete assignments: below the configured completion target.
- High support priority: two or more indicators breached.
- Needs attention: one indicator breached.
- On track: no available configured indicators breached.

These classifications are intended to support human review, not automatically judge students.

## 🧠 Machine Learning Laboratory

The exploratory ML module benchmarks:

- Ridge Regression
- Random Forest Regressor
- Extra Trees Regressor
- HistGradientBoosting Regressor

Evaluation methodology:

- Five-fold cross-validation.
- Mean Absolute Error (MAE).
- R² score.
- Cross-validation variation.
- Pipeline-based preprocessing.
- Imputation, encoding and scaling within validation folds.

The target assessment score is excluded from model inputs. Demographic proxy fields can also be excluded.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Application | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualisation | Plotly |
| Machine Learning | Scikit-learn |
| Statistical Analysis | SciPy |
| Data Acquisition | Requests |
| Testing | Pytest |

## 🏗️ Project Architecture

```text
Student-Performance-Feature-Engineering/
│
├── app.py
│
├── src/
│   ├── __init__.py
│   ├── analytics.py
│   ├── data_engine.py
│   └── model.py
│
├── tests/
│   ├── conftest.py
│   └── test_analytics.py
│
├── assets/
│   └── dashboard.png
│
├── Data_Quality_Analysis.ipynb
├── Missing_Value_Handling_Strategies.ipynb
├── Outlier_Detection_and_Treatment.ipynb
├── Student_Performance_Feature_Engineering.ipynb
│
├── requirements.txt
└── README.md
