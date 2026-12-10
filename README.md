# Student Segmentation and Personalized Course Recommendation System – EduPro
## Data Analytics Internship Project | Unified Mentor

**Project Title:** Student Segmentation and Personalized Course Recommendation System for EduPro
**Internship Organization:** Unified Mentor  
**Project Domain:** Data Analytics & Machine Learning  
**Project Type:** Internship Research Project  
**Developed By:** Amit Kumar Jain

---

## 1. Project Overview
The **Student Segmentation and Personalized Course Recommendation System** is a Data Analytics and Machine Learning project developed using the EduPro online learning platform dataset.
The main purpose of this project is to analyse student information, course details, teacher information, and transaction records to understand student behaviour and purchasing patterns.
The project uses Exploratory Data Analysis (EDA), Feature Engineering, and the K-Means Clustering algorithm to identify different groups of students and develop a personalized course recommendation approach.
The analytical findings can help an online learning platform understand student preferences, improve course discovery, and support data-driven business decisions.

## 2. Problem Statement
Online learning platforms offer multiple courses across different categories and difficulty levels. However, every student has different learning interests, preferences, and purchasing behaviour.
Providing the same course recommendations to all students may not fulfil their individual requirements.
This project addresses the problem by analysing student transaction data, identifying meaningful student segments, and developing a personalized course recommendation approach.

## 3. Project Objectives

- Understand and analyse the EduPro dataset.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Identify student purchasing behaviour and course preferences.
- Create meaningful features for student segmentation.
- Apply K-Means Clustering to group students.
- Develop a personalized course recommendation approach.
- Create visualizations and an interactive Streamlit dashboard.
- Provide data-driven business recommendations.

## 4. Dataset Description

The project uses an Excel workbook named **EduPro Online Platform.xlsx**, containing four worksheets.
| Worksheet | Records | Description |
|---|---:|---|
| Users | 3,000 | Student demographic information |
| Teachers | 60 | Teacher details and expertise |
| Courses | 60 | Course categories, levels, prices, and ratings |
| Transactions | 10,000 | Student course transaction records |
| **Total** | **13,120** | **Combined records** |

### Important Dataset Fields
**Users**
- UserID
- UserName
- Age
- Gender
- Email

**Teachers**
- TeacherID
- TeacherName
- Age
- Gender
- Expertise
- YearsOfExperience
- TeacherRating

**Courses**
- CourseID
- CourseName
- CourseCategory
- CourseType
- CourseLevel
- CoursePrice
- CourseDuration
- CourseRating

**Transactions**
- TransactionID
- UserID
- CourseID
- TransactionDate
- Amount
- PaymentMethod
- TeacherID

## 5. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| K-Means Clustering | Student segmentation |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Data analysis and experimentation |
| Microsoft Excel | Dataset storage |

## 6. Project Methodology

The project follows these major steps:
1. **Data Collection:** Load the EduPro Excel dataset.
2. **Data Inspection:** Understand the dataset structure, columns, and records.
3. **Data Cleaning:** Check missing values, duplicates, and inconsistent data.
4. **Data Preprocessing:** Convert data types and combine relevant worksheets.
5. **Exploratory Data Analysis:** Analyse student demographics, course preferences, and transaction patterns.
6. **Feature Engineering:** Create student-level analytical features.
7. **Student Segmentation:** Apply K-Means Clustering to identify groups of students.
8. **Course Recommendation:** Develop a recommendation approach using student transaction history and segment information.
9. **Model Evaluation:** Evaluate clustering quality and review recommendation relevance.
10. **Dashboard Development:** Present analytical findings through Streamlit.
11. **Business Recommendations:** Suggest improvements based on analytical findings.

## 7. Student Segmentation

K-Means Clustering is used to group students based on selected behavioural and transaction-related features.
Potential features include:
- Total Transactions
- Total Spending
- Average Spending
- Number of Unique Courses
- Course Category Preferences

The resulting clusters can be analysed and assigned meaningful descriptions based on their actual characteristics.

## 8. Personalized Course Recommendation

The recommendation approach uses available student transaction information and course details to identify potentially relevant courses.
The system aims to:
- Understand previously purchased courses.
- Identify frequently selected course categories.
- Consider relevant course levels.
- Suggest courses that students have not previously purchased.
- Use student segment information to support recommendations.

**Note:** Recommendation effectiveness must be evaluated using appropriate validation data. Recommendation clicks, course completion, and conversion outcomes are not available in the identified source workbook.

## 9. Project Folder Structure

The following is a suggested GitHub repository structure. Adjust the filenames to match the files actually uploaded.
```text
EduPro-Student-Segmentation/
│
├── Dataset/
│   └── EduPro Online Platform.xlsx
│
├── Notebooks/
│   ├── 01_Data_Inspection.ipynb
│   ├── 02_Data_Cleaning_Preprocessing.ipynb
│   ├── 03_Exploratory_Data_Analysis.ipynb
│   ├── 04_Feature_Engineering.ipynb
│   ├── 05_KMeans_Clustering.ipynb
│   ├── 06_Course_Recommendation.ipynb
│   └── 07_Model_Evaluation.ipynb
│
├── Dashboard/
│   └── app.py
│
├── Reports/
│   └── Research_Report.pdf
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 10. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/EduPro-Student-Segmentation.git
```

### Step 2: Open the Project Folder

```bash
cd EduPro-Student-Segmentation
```

### Step 3: Create a Virtual Environment
```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```
source venv/bin/activate
```
### Step 4: Install Required Libraries
```bash
pip install -r requirements.txt
```

### Step 5: Run the Jupyter Notebook
```bash
jupyter notebook
```
Open the required notebook and execute the cells in sequence.

### Step 6: Run the Streamlit Dashboard
If the dashboard file is named `app.py`, run:

```bash
streamlit run Dashboard/app.py
```

## 11. Expected Outcomes
- Understanding student demographics and purchasing behaviour.
- Identification of popular course categories.
- Student segmentation using K-Means Clustering.
- Development of a personalized course recommendation approach.
- Interactive visualization of analytical findings.
- Business recommendations for improving course discovery and student engagement.

## 12. Limitations
- The dataset does not contain detailed student learning progress.
- Examination scores and course completion records are unavailable.
- Recommendation clicks and acceptance records are not available.
- Student interests are inferred from available information and transaction history.
- Real-world recommendation conversion improvements cannot be established from the current dataset alone.

## 13. Future Scope
The project can be enhanced in the future by:
- Integrating student feedback and learning progress.
- Including course completion and performance records.
- Developing advanced recommendation algorithms.
- Implementing collaborative filtering.
- Adding real-time recommendation functionality.
- Evaluating recommendations using actual user interactions.
- Deploying the dashboard as an online application.

## 14. Conclusion
This project demonstrates how Data Analytics and Machine Learning can be used to understand student behaviour and support personalized course recommendations in an online learning platform.
By combining data cleaning, exploratory analysis, feature engineering, and K-Means Clustering, the project provides a structured approach to identifying student segments and understanding course preferences.
The project was undertaken as part of the **Data Analytics Internship with Unified Mentor**.

---

## 15. Acknowledgement
I sincerely thank **Unified Mentor** for providing me with the opportunity to work on this Data Analytics Internship Project.
This project helped me improve my practical understanding of Python, Data Analytics, Data Visualization, and Machine Learning. It also provided valuable experience in working with a real-world-style analytical problem and developing a structured solution.

**Developed By:** Amit Kumar Jain  
**Internship Organization:** Unified Mentor  
**Project:** EduPro – Student Segmentation and Personalized Course Recommendation System

---

## Connect
**GitHub:** https://github.com/akjain09/EduPro-Student-Segmentation 
**LinkedIn:** linkedin.com/in/amit-kumar-jain-4b943477
