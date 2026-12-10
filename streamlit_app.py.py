#Import and inspect the dataset

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "dataset/EduPro Online Platform.xlsx"

users = pd.read_excel(file_path, sheet_name="Users")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")
teachers = pd.read_excel(file_path, sheet_name="Teachers")

print(users.head())
print(courses.head())
print(transactions.head())
print(teachers.head())

#check the structure
print(users.info())
print(courses.info())
print(transactions.info())
print(teachers.info())

#Check missing values
print(users.isnull().sum())
print(courses.isnull().sum())
print(transactions.isnull().sum())
print(teachers.isnull().sum())

#Check duplicates
print(users.duplicated().sum())
print(courses.duplicated().sum())
print(transactions.duplicated().sum())
print(teachers.duplicated().sum())

#Check relationships between tables
print(transactions["UserID"].isin(users["UserID"]).all())
print(transactions["CourseID"].isin(courses["CourseID"]).all())
print(transactions["TeacherID"].isin(teachers["TeacherID"]).all())


#Data cleaning and integration
transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"])

#First, convert dates
df = transactions.merge(
    users,
    on="UserID",
    how="left")

#Merge Users with Transactions
df = df.merge(
    courses,
    on="CourseID",
    how="left")

#Merge Courses
df = df.merge(
    teachers,
    on="TeacherID",
    how="left")

print(df.shape)
print(df.head())

#1-Student age distribution
plt.figure(figsize=(8,5))
sns.histplot(users["Age"], bins=10, kde=True)
plt.title("Student Age Distribution")
plt.show()

#2-Gender distribution
sns.countplot(data=users, x="Gender")
plt.title("Student Gender Distribution")
plt.show()

#3-Course analysis-Most popular course categories
category = df["CourseCategory"].value_counts()
category.plot(kind="bar", figsize=(10,5))
plt.title("Course Category Enrollment")
plt.ylabel("Number of Enrollments")
plt.show()

#4-Course level distribution
sns.countplot(
    data=courses,
    x="CourseLevel",
    order=["Beginner", "Intermediate", "Advanced"]
)
plt.title("Course Level Distribution")
plt.show()

#5-Free vs Paid courses
sns.countplot(data=courses, x="CourseType")
plt.title("Free vs Paid Courses")
plt.show()

#6-Transaction analysis - Monthly enrollment trends
df["Month"] = df["TransactionDate"].dt.month
monthly = df.groupby("Month").size()
monthly.plot(kind="line", marker="o")
plt.title("Monthly Enrollment Trend")
plt.xlabel("Month")
plt.ylabel("Enrollments")
plt.show()

#7-Revenue by course category
revenue = df.groupby("CourseCategory")["Amount"].sum()
revenue.plot(kind="bar", figsize=(10,5))
plt.title("Revenue by Course Category")
plt.show()

#8-Average spending by student
spending = df.groupby("UserID")["Amount"].sum()
sns.histplot(spending, bins=30)
plt.title("Student Spending Distribution")
plt.show()

#9-Student behavior analysis: Number of courses enrolled per student
student_courses = df.groupby("UserID")["CourseID"].nunique()
sns.histplot(student_courses, bins=15)
plt.title("Courses Enrolled per Student")
plt.show()

#10-Course ratings by category
sns.boxplot(
    data=courses,
    x="CourseCategory",
    y="CourseRating")
plt.xticks(rotation=90)
plt.title("Course Ratings by Category")
plt.show()

#Create student-level aggregation
student_features = df.groupby("UserID").agg(

    TotalCourses=("CourseID", "nunique"),

    TotalSpending=("Amount", "sum"),

    AvgSpending=("Amount", "mean"),

    CategoryDiversity=("CourseCategory", "nunique"),

    AvgCourseRating=("CourseRating", "mean"),

    LastEnrollment=("TransactionDate", "max"),

    FirstEnrollment=("TransactionDate", "min")

).reset_index()

#Create course preference features - Preferred category
preferred_category = (
    df.groupby("UserID")["CourseCategory"]
    .agg(lambda x: x.mode().iloc[0])
    .reset_index(name="PreferredCategory"))

#Create course preference features - Preferred level
preferred_level = (
    df.groupby("UserID")["CourseLevel"]
    .agg(lambda x: x.mode().iloc[0])
    .reset_index(name="PreferredLevel"))

#Create course preference features - Create free and paid course ratios
free_ratio = (
    df.assign(IsFree=df["CourseType"].eq("Free"))
    .groupby("UserID")["IsFree"]
    .mean()
    .reset_index(name="FreeCourseRatio"))

#Create course preference features - Create learning depth features
level_features = pd.crosstab(
    df["UserID"],
    df["CourseLevel"],
    normalize="index"
).reset_index()

#Combine all features
student_features = student_features.merge(
    preferred_category, on="UserID")

student_features = student_features.merge(
    preferred_level, on="UserID")

student_features = student_features.merge(
    free_ratio, on="UserID")

student_features = student_features.merge(
    level_features, on="UserID", how="left")

#Calculate enrollment frequency
student_features["ActiveMonths"] = (
    (student_features["LastEnrollment"].dt.year -
     student_features["FirstEnrollment"].dt.year) * 12
    +
    (student_features["LastEnrollment"].dt.month -
     student_features["FirstEnrollment"].dt.month)
    + 1)

student_features["EnrollmentFrequency"] = (
    student_features["TotalCourses"] /
    student_features["ActiveMonths"])

#Calculate days since last enrollment using a fixed reference date, such as 31 December 2025
reference_date = pd.Timestamp("2025-12-31")
student_features["DaysSinceLastEnrollment"] = (
    reference_date -
    student_features["LastEnrollment"]).dt.days

#save the csv file
student_features.to_csv(
    "outputs/student_features.csv",
    index=False)

