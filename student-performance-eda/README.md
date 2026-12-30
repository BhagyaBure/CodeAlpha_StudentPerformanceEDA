# Student Performance Exploratory Data Analysis (EDA)

A beginner-friendly, portfolio-ready **Data Analytics project** built with **Python, Pandas, NumPy, Matplotlib, Seaborn, and Jupyter Notebook**. It demonstrates the complete end-to-end EDA workflow—from inspecting raw data and fixing real-world quality issues to answering analytical questions, creating clean visualizations, and presenting actionable insights for a **Data Analyst internship interview**.

---

## Project Objective

Analyze academic performance across **120 unique students** in four core subjects (**Mathematics, Python, SQL, and Aptitude**) alongside **Attendance Percentage** to:
- Identify subject-wise strengths, weaknesses, and overall score distributions
- Determine pass/fail rates and the root causes of student failures
- Measure the relationship between attendance and exam performance
- Spot top performers, at-risk students needing improvement, and notable outliers
- Translate findings into clear, practical recommendations

---

## Project Structure

```text
student-performance-eda/
├── dataset/
│   ├── generate_dataset.py              # Reproducible raw dataset generator (seed=42)
│   ├── student_performance_raw.csv      # Raw data (123 rows, with intentional issues)
│   └── student_performance_cleaned.csv  # Cleaned data (120 unique students, 0 nulls)
├── notebooks/
│   └── student_performance_eda.ipynb    # Full step-by-step EDA notebook with outputs
├── visualizations/
│   ├── 01_subject_wise_average_marks.png
│   ├── 02_student_performance_histogram.png
│   ├── 03_pass_fail_distribution.png
│   ├── 04_attendance_vs_marks_scatter.png
│   ├── 05_subject_wise_comparison_boxplot.png
│   ├── 06_correlation_heatmap.png
│   ├── 07_top_10_students.png
│   └── 08_gender_wise_performance.png
├── requirements.txt                     # Python dependencies
└── README.md                            # Project documentation & interview guide
```

---

## Dataset Overview

Each student record contains **11 columns**:
- `Student ID`, `Student Name`, `Gender`
- `Mathematics Marks`, `Python Marks`, `SQL Marks`, `Aptitude Marks` *(0–100)*
- `Attendance Percentage` *(0–100%)*
- `Total Marks` *(sum of 4 subjects, 0–400)*
- `Average Marks` *(mean of 4 subjects, 0–100)*
- `Result` *(`Pass` if every subject ≥ 40, else `Fail`)*

### Intentional Raw Data Quality Issues (Cleaned in Notebook)
- **3 exact duplicate rows** (`STU015`, `STU042`, `STU088`) → removed
- **2 impossible out-of-range typos** (`STU019` Math = `108.0`, `STU083` Attendance = `112.5%`) → converted to `NaN` and imputed
- **6 missing numeric values** across input columns → imputed with **column median** (robust to outliers)
- **Derived columns recalculated** (`Total Marks`, `Average Marks`, `Result`) after cleaning so no stale values remain

---

## Key Findings at a Glance

| Metric | Result |
| :--- | :--- |
| Clean Students Analyzed | **120** (62 Male, 58 Female) |
| Overall Average Score | **70.06 / 100** (Median: **71.38**) |
| Highest-Scoring Subject | **SQL Marks** — **78.56** average (0 failures) |
| Lowest-Scoring Subject | **Mathematics Marks** — **61.60** average (18 failures, widest spread) |
| Pass / Fail Split | **102 Passed (85.0%)** / **18 Failed (15.0%)** |
| Top Student | **Mansi Malhotra (`STU030`)** — **97.25%** (389 / 400) |
| Attendance–Marks Correlation | **`r = 0.564`** (moderate positive relationship) |
| Students Needing Improvement | **23 students** (18 Failed + 5 Passed with average < 55) |

### Biggest Insights
1. **Mathematics drives 100% of failures:** Every single one of the 18 failing students scored below 40 in Mathematics (2 also scored below 40 in Aptitude)—even though **all 18 still had an overall average ≥ 40%**.
2. **Attendance strongly tracks performance:** Students with **> 80% attendance** average **77.20 marks** (**92.3% pass rate**), compared to **61.25 marks** (**69.6% pass rate**) for students with **≤ 65% attendance**.
3. **Outliers prove correlation ≠ causation:**
   - *Self-learner (`STU011 Saanvi Malhotra`)*: `52.0%` attendance yet **86.75** average (`Pass`).
   - *High-attendance struggler (`STU066 Abhishek Thakur`)*: `94.5%` attendance yet **52.75** average (`Fail` in Math & Aptitude).
4. **No major gender gap:** Male and Female students score very similarly across subjects and split **5–5** in the Top 10.

---

## How to Run This Project Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **(Optional) Regenerate the raw dataset:**
   ```bash
   python dataset/generate_dataset.py
   ```
3. **Launch Jupyter Notebook and open the EDA:**
   ```bash
   jupyter notebook notebooks/student_performance_eda.ipynb
   ```
4. **Run all cells** (`Kernel → Restart & Run All`) to reproduce the cleaned CSV and all 8 charts inside `visualizations/`.

---

## Data Analyst Internship Interview Prep

### Common Questions You Should Be Ready to Answer
1. **Why did you use median imputation instead of mean imputation?**  
   *Median is less sensitive to outliers and skewed distributions, making it safer when filling missing numeric data without artificially pulling the average up or down.*
2. **Why did you recalculate `Total Marks`, `Average Marks`, and `Result` after cleaning?**  
   *Because modifying or imputing source columns makes previously exported totals and pass/fail flags stale. Always recompute derived columns after cleaning to preserve data integrity.*
3. **Does a correlation of `r = 0.564` mean attendance causes higher marks?**  
   *No—correlation does not prove causation. Other factors like study habits, prior foundation, and motivation may drive both attendance and scores. Outliers like `STU011` and `STU066` illustrate this clearly.*
4. **Why show a boxplot in addition to a bar chart of subject averages?**  
   *A bar chart only shows the average, hiding how spread out scores are. The boxplot revealed that Mathematics not only has the lowest average but also the widest variance, with 18 students falling below the 40-mark pass threshold.*
5. **What is the most actionable recommendation from your analysis?**  
   *Targeted remedial Mathematics coaching and practice sessions, plus early-warning alerts when attendance drops below 70%. Since all 18 failures involve Mathematics despite overall averages ≥ 40%, focused Math support gives the highest ROI.*
