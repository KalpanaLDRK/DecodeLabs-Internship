# 🚀 AI Tech Stack Recommender

An AI-powered recommendation system that suggests the most suitable technology career roles based on a user's skills. The project uses **TF-IDF-inspired feature weighting** and **Cosine Similarity** to compare user skills with predefined career role profiles and generate ranked recommendations.

This project was developed as **Project 3 – AI Recommendation Logic** for the **DecodeLabs AI Internship (2026)**.

---

## 📌 Features

- 🔹 AI-powered career recommendations
- 🔹 Content-Based Recommendation System
- 🔹 TF-IDF-inspired feature weighting
- 🔹 Cosine Similarity matching
- 🔹 Multi-word skill recognition
- 🔹 Displays the Top 5 matching career roles
- 🔹 Similarity percentage for each recommendation
- 🔹 Visual similarity progress bar
- 🔹 Shows matching skills
- 🔹 Suggests new skills to learn
- 🔹 Input validation
- 🔹 Clean and colorful terminal interface
- 🔹 Recommend Again / Exit menu

---

## 🧠 How It Works

1. The user enters at least **three skills** separated by commas.
2. The program reads career role information from the dataset.
3. Skills are converted into searchable text.
4. TF-IDF-inspired weighting assigns importance to each skill.
5. Cosine Similarity compares the user's skills with every career role.
6. Career roles are ranked based on similarity scores.
7. The Top 5 most relevant recommendations are displayed.

---

## 🛠 Technologies Used

- Python 3
- Python Standard Library
- Colorama

---

## 📂 Project Structure

```text
Task-3-KalpanaLiyanage/
│
├── tech_stack_recommender.py
├── README.md
├── requirements.txt
├── sample_output.txt
│
└── data/
    └── raw_skills.csv
```

---

## 📊 Dataset Format

The dataset is stored in:

```text
data/raw_skills.csv
```

Example:

```csv
role,skills
Data Scientist,"python, machine learning, statistics, sql, pandas, numpy"
Cloud Engineer,"aws, cloud computing, linux, docker, automation"
DevOps Engineer,"linux, docker, kubernetes, aws, automation, ci/cd"
```

Skills are stored as comma-separated values to preserve multi-word skills.

---

## ⚙ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project folder:

```bash
cd Task-3-KalpanaLiyanage
```

Install the required dependency:

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

Run the application using:

```bash
python tech_stack_recommender.py
```

---

## 💻 Example Input

```text
python, cloud computing, automation, docker
```

---

## 📈 Example Output

```text
============================================================
              AI TECH STACK RECOMMENDER
============================================================

1. DevOps Engineer

Similarity Score : 41.37%

Match Strength:
████████░░░░░░░░░░░░

Matching Skills
• Cloud Computing
• Automation
• Docker

Suggested Skills To Learn
• Linux
• Kubernetes
• AWS
• CI/CD
```

---

## 🧮 Recommendation Algorithm

The recommendation engine follows these steps:

- Parse user skills
- Normalize text
- Generate TF-IDF-inspired feature vectors
- Calculate Cosine Similarity
- Rank career roles by similarity score
- Display the Top 5 recommendations

---

## 📚 Why Cosine Similarity?

Cosine Similarity measures the angle between two vectors rather than their magnitude.

### Advantages

- Ideal for text-based recommendation systems
- Produces normalized similarity scores
- Handles sparse feature vectors effectively
- Widely used in modern recommendation engines

---

## 🎯 Project Objectives

- Accept user skill input
- Match user preferences using similarity logic
- Recommend suitable technology career roles
- Explain why recommendations were selected
- Suggest additional skills for learning

---

## ✨ Future Improvements

- Add hundreds of technology career roles
- Include career descriptions
- Display estimated salary ranges
- Add beginner/intermediate/advanced skill levels
- Save recommendation history
- Export recommendations to CSV
- Develop a graphical user interface
- Build a web-based version using Flask or Streamlit

---

## 👨‍💻 Author

**Kalpana Ruwanthi**

Artificial Intelligence Intern – DecodeLabs (2026)

---

## 📜 License

This project was created for educational purposes as part of the DecodeLabs AI Internship Program.