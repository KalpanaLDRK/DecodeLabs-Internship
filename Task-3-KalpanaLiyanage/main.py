from collections import Counter
from pathlib import Path
import csv
import math
import re
import sys

try:
    from colorama import Fore, init

    init(autoreset=True)
except ModuleNotFoundError:
    class Fore:
        CYAN = ""
        GREEN = ""
        MAGENTA = ""
        RED = ""
        WHITE = ""
        YELLOW = ""


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "raw_skills.csv"
REQUIRED_COLUMNS = {"role", "skills"}
BAR_LENGTH = 20
ROADMAP_LIMIT = 5

ACRONYMS = {
    "ai": "AI",
    "api": "API",
    "ar": "AR",
    "aws": "AWS",
    "cd": "CD",
    "ci": "CI",
    "ci/cd": "CI/CD",
    "cnn": "CNN",
    "css": "CSS",
    "html": "HTML",
    "ios": "iOS",
    "iot": "IoT",
    "ip": "IP",
    "nlp": "NLP",
    "qa": "QA",
    "sql": "SQL",
    "tcp/ip": "TCP/IP",
    "ui": "UI",
    "ui/ux": "UI/UX",
    "ux": "UX",
    "vr": "VR",
}


def print_line():
    print(Fore.CYAN + "=" * 60)


def normalize_text(text):
    return re.sub(r"\s+", " ", str(text).strip().lower())


def parse_skills(text):
    normalized = normalize_text(text)

    if not normalized:
        return []

    if "," in normalized or ";" in normalized:
        raw_skills = re.split(r"[,;]", normalized)
    else:
        raw_skills = normalized.split()

    skills = []
    seen = set()

    for raw_skill in raw_skills:
        skill = normalize_text(raw_skill)

        if skill and skill not in seen:
            skills.append(skill)
            seen.add(skill)

    return skills


def format_skill(skill):
    parts = []

    for word in skill.split():
        parts.append(ACRONYMS.get(word, word.capitalize()))

    return " ".join(parts)


def skills_to_searchable_text(skills):
    return " ".join(skills)


def load_dataset():
    try:
        with DATASET_PATH.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            missing_columns = REQUIRED_COLUMNS.difference(reader.fieldnames or [])

            if missing_columns:
                print(Fore.RED + "Error: dataset is missing required columns.")
                print(Fore.RED + f"Missing: {', '.join(sorted(missing_columns))}")
                return None

            roles = []
            for row in reader:
                role = normalize_text(row.get("role", ""))
                skills = parse_skills(row.get("skills", ""))

                if role and skills:
                    roles.append(
                        {
                            "role": role.title(),
                            "skills": skills,
                            "skills_text": skills_to_searchable_text(skills),
                        }
                    )

    except FileNotFoundError:
        print(Fore.RED + f"Error: dataset file not found at {DATASET_PATH}")
        return None

    if not roles:
        print(Fore.RED + "Error: dataset does not contain any valid role data.")
        return None

    return roles


def show_header():
    print_line()
    print(Fore.YELLOW + "              AI TECH STACK RECOMMENDER")
    print_line()
    print("Find the career path that best matches your skills.")
    print("Enter at least 3 skills separated by commas.")
    print()
    print(Fore.GREEN + "Example: python, cloud computing, automation")
    print_line()


def get_user_input():
    raw_skills = input(Fore.WHITE + "\nEnter your skills: ")
    parsed_skills = parse_skills(raw_skills)

    while len(parsed_skills) < 3:
        print(Fore.RED + "Please enter at least 3 skills.")
        raw_skills = input("Enter your skills: ")
        parsed_skills = parse_skills(raw_skills)

    return parsed_skills


def build_terms(text):
    words = normalize_text(text).split()
    bigrams = [f"{words[index]} {words[index + 1]}" for index in range(len(words) - 1)]
    return words + bigrams


def calculate_idf(documents):
    total_documents = len(documents)
    document_frequency = Counter()

    for document in documents:
        document_frequency.update(set(build_terms(document)))

    return {
        term: math.log((1 + total_documents) / (1 + frequency)) + 1
        for term, frequency in document_frequency.items()
    }


def vectorize(text, idf_scores):
    terms = build_terms(text)
    term_counts = Counter(terms)
    total_terms = len(terms) or 1

    return {
        term: (count / total_terms) * idf_scores.get(term, 0)
        for term, count in term_counts.items()
    }


def cosine_score(vector_a, vector_b):
    common_terms = set(vector_a).intersection(vector_b)
    dot_product = sum(vector_a[term] * vector_b[term] for term in common_terms)

    magnitude_a = math.sqrt(sum(value * value for value in vector_a.values()))
    magnitude_b = math.sqrt(sum(value * value for value in vector_b.values()))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot_product / (magnitude_a * magnitude_b)


def recommend_roles(user_skills, roles, top_n=5):
    user_text = skills_to_searchable_text(user_skills)
    documents = [role["skills_text"] for role in roles] + [user_text]
    idf_scores = calculate_idf(documents)
    user_vector = vectorize(user_text, idf_scores)

    recommendations = []
    for role in roles:
        role_vector = vectorize(role["skills_text"], idf_scores)
        score = cosine_score(user_vector, role_vector)

        if score > 0:
            recommendations.append(
                {
                    "role": role["role"],
                    "skills": role["skills"],
                    "similarity_score": score,
                }
            )

    recommendations.sort(key=lambda item: item["similarity_score"], reverse=True)
    return recommendations[:top_n]


def get_matching_skills(user_skills, role_skills):
    user_set = set(user_skills)
    role_set = set(role_skills)
    return [skill for skill in user_skills if skill in role_set and skill in user_set]


def get_suggested_skills(user_skills, role_skills):
    user_set = set(user_skills)
    return [skill for skill in role_skills if skill not in user_set][:ROADMAP_LIMIT]


def similarity_bar(score):
    percentage = score * 100
    filled_blocks = round((percentage / 100) * BAR_LENGTH)
    empty_blocks = BAR_LENGTH - filled_blocks
    filled_char, empty_char = get_bar_characters()
    return filled_char * filled_blocks + empty_char * empty_blocks


def get_bar_characters():
    encoding = sys.stdout.encoding or "utf-8"

    try:
        "█░".encode(encoding)
        return "█", "░"
    except UnicodeEncodeError:
        return "#", "-"


def display_results(results, user_skills):
    print()
    print_line()
    print(Fore.YELLOW + "              TOP CAREER RECOMMENDATIONS")
    print_line()

    if not results:
        print(Fore.RED + "\nSorry, no suitable career matches were found.")
        print("\nTry skills like:")
        print(Fore.GREEN + "python, java, cloud computing, docker, machine learning, sql, aws, react")
        return

    for number, row in enumerate(results, start=1):
        percentage = round(row["similarity_score"] * 100, 2)
        matched_skills = get_matching_skills(user_skills, row["skills"])
        suggested_skills = get_suggested_skills(user_skills, row["skills"])

        print(Fore.GREEN + f"\n{number}. {row['role']}")
        print(Fore.YELLOW + f"   Similarity Score: {percentage}%")
        print(Fore.YELLOW + f"   Match Strength : {similarity_bar(row['similarity_score'])} {percentage}%")

        print(Fore.CYAN + "\n   Related Skills:")
        for skill in row["skills"]:
            print(f"   - {format_skill(skill)}")

        print(Fore.MAGENTA + "\n   Matching Skills:")
        if matched_skills:
            for skill in matched_skills:
                print(f"   - {format_skill(skill)}")
            print(f"   Matched {len(matched_skills)} out of {len(user_skills)} entered skills.")
        else:
            print("   Recommended based on related skill similarity.")

        print(Fore.CYAN + "\n   Suggested Skills To Learn Next:")
        if suggested_skills:
            for skill in suggested_skills:
                print(f"   - {format_skill(skill)}")
        else:
            print("   - You already entered the main skills for this role.")

        print(Fore.CYAN + "-" * 60)


def show_menu():
    print()
    print_line()
    print("1. Recommend Again")
    print("2. Exit")
    print_line()

    return input("Choose an option: ").strip()


def main():
    roles = load_dataset()

    if roles is None:
        return

    while True:
        show_header()
        user_skills = get_user_input()
        results = recommend_roles(user_skills, roles)
        display_results(results, user_skills)

        choice = show_menu()

        if choice == "1":
            continue
        if choice == "2":
            print(Fore.GREEN + "\nThank you for using AI Tech Stack Recommender!")
            break

        print(Fore.RED + "\nInvalid choice. Exiting program.")
        break


if __name__ == "__main__":
    main()
