# Experiment 10: Prompt Design and Evaluation
# Using Pandas and rule-based scoring
import pandas as pd
from pathlib import Path

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Read the weak and improved prompts
df = pd.read_csv(BASE_DIR / "experiment_10_prompt_evaluation.csv")

# Keywords that show each quality criterion in a prompt
criteria = {
    "Role": ["act as", "you are"],
    "Context": ["student", "manager", "college", "project", "report"],
    "Clear task": ["explain", "draft", "review", "summarize", "compare"],
    "Constraints": ["words", "bullet", "under", "three", "five"],
    "Output format": ["table", "subject", "bullet points", "example"]
}

# Function to return the criteria that a prompt satisfies
def evaluate_prompt(prompt):
    text = prompt.lower()
    satisfied = []
    for name, keywords in criteria.items():
        if any(word in text for word in keywords):
            satisfied.append(name)
    return satisfied

# Score every prompt as the number of criteria it satisfies (out of 5)
df["Weak_Score"] = df["Weak_Prompt"].apply(lambda p: len(evaluate_prompt(p)))
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda p: len(evaluate_prompt(p)))

# Display the evaluation of each prompt pair
print("----- PROMPT DESIGN AND EVALUATION -----")
for _, row in df.iterrows():
    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score     : {row['Weak_Score']}/5")
    print(f"Improved prompt score : {row['Improved_Score']}/5")
    print("Satisfied features    :", ", ".join(evaluate_prompt(row["Improved_Prompt"])))
    if row["Improved_Score"] > row["Weak_Score"]:
        print("Evaluation            : Improved")
    else:
        print("Evaluation            : Needs review")

# Display the average score of weak and improved prompts
print("\n----- OVERALL SUMMARY -----")
print("Average weak prompt score    :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
