"""
Reproducible sample dataset generator for the
"Student Performance Exploratory Data Analysis" project.

Generates 120 realistic student records plus a small, controlled set of
data quality issues (duplicate rows, missing values, and out-of-range values)
so the EDA notebook can demonstrate real-world data cleaning.

Output:
    dataset/student_performance_raw.csv (123 rows, 11 columns)
"""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_dataset(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n_students = 120

    # Pool of realistic unique first names split by gender
    male_first_names = [
        "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan",
        "Krishna", "Ishaan", "Shaurya", "Atharv", "Advik", "Pranav", "Advaith", "Aryan",
        "Dhruv", "Kabir", "Ritvik", "Aarush", "Kian", "Darsh", "Rohan", "Karthik",
        "Nikhil", "Rahul", "Siddharth", "Varun", "Yash", "Harsh", "Dev", "Raghav",
        "Kunal", "Tanmay", "Manav", "Gaurav", "Nitin", "Saurabh", "Deepak", "Mohit",
        "Rajat", "Tushar", "Akash", "Vikram", "Suresh", "Pankaj", "Ankit", "Abhishek",
        "Shubham", "Mayank", "Rishi", "Lakshya", "Chirag", "Samarth", "Omkar", "Pratik",
        "Sarthak", "Uday", "Vedant", "Tejas", "Kartikeya", "Jayesh",
    ]
    female_first_names = [
        "Aanya", "Diya", "Ananya", "Saanvi", "Aadhya", "Pari", "Kiara", "Myra",
        "Ira", "Meera", "Riya", "Kavya", "Ishita", "Sneha", "Pooja", "Neha",
        "Priya", "Shreya", "Aditi", "Tanvi", "Nisha", "Kriti", "Swati", "Divya",
        "Anjali", "Simran", "Muskan", "Khushi", "Sakshi", "Aishwarya", "Bhavna", "Chitra",
        "Deepika", "Esha", "Gargi", "Harshita", "Jhanvi", "Komal", "Lavanya", "Mansi",
        "Nandini", "Pallavi", "Radhika", "Roshni", "Sana", "Shruti", "Sonali", "Tanya",
        "Vaishnavi", "Vidya", "Zoya", "Prerna", "Nikita", "Kajal", "Payal", "Garima",
        "Srishti", "Trisha", "Ritika", "Suhani", "Aakriti", "Bhoomi",
    ]
    last_names = [
        "Sharma", "Verma", "Patel", "Reddy", "Nair", "Iyer", "Gupta", "Singh",
        "Kumar", "Joshi", "Kulkarni", "Deshmukh", "Mehta", "Malhotra", "Kapoor", "Rao",
        "Menon", "Choudhary", "Agarwal", "Bansal", "Mishra", "Pandey", "Tiwari", "Sinha",
        "Bhat", "Shetty", "Gowda", "Pillai", "Chauhan", "Thakur", "Saxena", "Bhatia",
    ]

    # Balanced mix: 62 Male, 58 Female (shuffled)
    genders = np.array(["Male"] * 62 + ["Female"] * 58)
    rng.shuffle(genders)

    rng.shuffle(male_first_names)
    rng.shuffle(female_first_names)

    m_idx = 0
    f_idx = 0
    names = []
    for g in genders:
        if g == "Male":
            first = male_first_names[m_idx]
            m_idx += 1
        else:
            first = female_first_names[f_idx]
            f_idx += 1
        last = rng.choice(last_names)
        names.append(f"{first} {last}")

    student_ids = [f"STU{i:03d}" for i in range(1, n_students + 1)]

    # Generate realistic attendance (%) between 42 and 99
    attendance = np.round(np.clip(rng.normal(loc=78, scale=13, size=n_students), 42, 99), 1)

    # Latent academic performance influenced by attendance + individual effort/ability
    # This produces a realistic moderate-to-strong positive correlation with attendance.
    attendance_effect = (attendance - 78) * 0.72
    ability = rng.normal(loc=0, scale=10.5, size=n_students)
    overall_factor = attendance_effect + ability

    # Subject-level marks with distinct difficulty and variance profiles:
    # - SQL: highest average, lowest variance (practical, approachable)
    # - Python: strong average, moderate variance
    # - Aptitude: moderate average, moderate-high variance
    # - Mathematics: lowest average, highest variance (most challenging subject)
    math_marks = np.round(np.clip(62 + overall_factor * 1.15 + rng.normal(0, 10.5, n_students), 20, 99))
    python_marks = np.round(np.clip(73 + overall_factor * 0.95 + rng.normal(0, 8.0, n_students), 28, 100))
    sql_marks = np.round(np.clip(79 + overall_factor * 0.80 + rng.normal(0, 6.8, n_students), 35, 100))
    aptitude_marks = np.round(np.clip(68 + overall_factor * 0.90 + rng.normal(0, 8.5, n_students), 25, 98))

    # Add two memorable, realistic outliers for EDA storytelling:
    # 1. Self-learner: low attendance but strong technical scores
    attendance[10] = 52.0
    math_marks[10] = 84.0
    python_marks[10] = 92.0
    sql_marks[10] = 90.0
    aptitude_marks[10] = 81.0

    # 2. High-attendance student struggling specifically in Math & Aptitude
    attendance[65] = 94.5
    math_marks[65] = 31.0
    python_marks[65] = 68.0
    sql_marks[65] = 74.0
    aptitude_marks[65] = 38.0

    # Build initial clean dataframe
    df = pd.DataFrame({
        "Student ID": student_ids,
        "Student Name": names,
        "Gender": genders,
        "Mathematics Marks": math_marks,
        "Python Marks": python_marks,
        "SQL Marks": sql_marks,
        "Aptitude Marks": aptitude_marks,
        "Attendance Percentage": attendance,
    })

    # Compute derived columns
    subject_cols = ["Mathematics Marks", "Python Marks", "SQL Marks", "Aptitude Marks"]
    df["Total Marks"] = df[subject_cols].sum(axis=1)
    df["Average Marks"] = (df["Total Marks"] / 4).round(2)
    # Pass criterion: student must score at least 40 in every subject
    df["Result"] = np.where((df[subject_cols] >= 40).all(axis=1), "Pass", "Fail")

    # ------------------------------------------------------------------
    # Inject realistic raw data issues for the Data Cleaning phase:
    # ------------------------------------------------------------------
    # 1. Missing values (6 NaNs across 5 numeric columns)
    df.loc[4, "Mathematics Marks"] = np.nan
    df.loc[22, "Python Marks"] = np.nan
    df.loc[39, "SQL Marks"] = np.nan
    df.loc[57, "Aptitude Marks"] = np.nan
    df.loc[73, "Attendance Percentage"] = np.nan
    df.loc[95, "Mathematics Marks"] = np.nan

    # Update derived columns to NaN where a subject mark is missing (realistic raw export)
    missing_subject_mask = df[subject_cols].isna().any(axis=1)
    df.loc[missing_subject_mask, ["Total Marks", "Average Marks", "Result"]] = np.nan

    # 2. Out-of-range invalid entries (2 classic data-entry typos > 100)
    df.loc[18, "Mathematics Marks"] = 108.0          # Invalid: > 100
    df.loc[82, "Attendance Percentage"] = 112.5      # Invalid: > 100%

    # Recompute derived columns for row 18 so raw CSV contains the tainted total too
    df.loc[18, "Total Marks"] = df.loc[18, subject_cols].sum()
    df.loc[18, "Average Marks"] = round(df.loc[18, "Total Marks"] / 4, 2)

    # 3. Duplicate rows (3 accidentally double-entered student records)
    duplicates = df.iloc[[14, 41, 87]].copy()
    df_raw = pd.concat([df, duplicates], ignore_index=True)

    return df_raw


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    output_path = project_root / "dataset" / "student_performance_raw.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df_raw = generate_dataset(seed=42)
    df_raw.to_csv(output_path, index=False)

    print(f"Saved raw dataset to: {output_path}")
    print(f"Raw shape: {df_raw.shape[0]} rows x {df_raw.shape[1]} columns")
    print(f"Duplicate rows injected: {df_raw.duplicated().sum()}")
    print("Missing values per column:")
    print(df_raw.isna().sum())


if __name__ == "__main__":
    main()
