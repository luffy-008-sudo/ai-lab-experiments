# Experiment 13: AI-Powered Study Assistant
# Using Pandas and keyword matching
import pandas as pd
import re
from pathlib import Path

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Read the study materials
df = pd.read_csv(BASE_DIR / "experiment_13_study_materials.csv")

# Function to split text into a set of lowercase words
def tokenize(text):
    return set(re.findall(r"[a-z]+", str(text).lower()))

# Function to find the study material that best matches the query
def retrieve_material(query):
    query_words = tokenize(query)
    scores = []
    for _, row in df.iterrows():
        text = f"{row['Topic']} {row['Concept']} {row['Explanation']} {row['Keywords']}"
        common = query_words & tokenize(text)
        scores.append(len(common) / max(len(query_words), 1))
    best = scores.index(max(scores))
    if scores[best] == 0:
        return None, 0
    return df.iloc[best], scores[best]

# Function to display study notes and a quiz for the query
def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return
    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")
    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])

# Show the available concepts and read the user's query
print("Available concepts:", ", ".join(df["Concept"]))
query = input("\nEnter a topic or concept to study: ")
study_assistant(query)
print("\nStudy assistant session completed.")
