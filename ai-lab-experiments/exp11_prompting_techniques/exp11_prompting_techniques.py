# Experiment 11: Role-Based, Zero-Shot, One-Shot and Few-Shot Prompting
import pandas as pd
from pathlib import Path

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Read the prompting examples
df = pd.read_csv(BASE_DIR / "experiment_11_prompting_techniques.csv")

# Keyword sets used to decide the sentiment of a sentence
positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

# Function to classify sentiment by counting positive and negative words
def sentiment_demo(sentence):
    words = set(sentence.lower().replace(".", "").replace(",", "").split())
    score = len(words & positive_words) - len(words & negative_words)
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    return "Neutral"

# Function to build the prompt for each prompting technique
def construct_prompt(row):
    role, task, text = row["Role"], row["Task"], row["Input_Text"]
    if row["Technique"] == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"
    if row["Technique"] == "One-Shot":
        return (f"You are a {role}. {task}. Example: {row['Example_Input']} -> "
                f"{row['Example_Output']}. New input: {text}")
    if row["Technique"] == "Few-Shot":
        return (f"You are a {role}. {task}. Examples: Excellent service -> Positive; "
                f"Poor quality -> Negative. New input: {text}")
    return f"Act as a {role}. {task}: {text}"

# Function to give a demonstration response using simple rules
def demo_response(row):
    task = row["Task"].lower()
    text = row["Input_Text"].lower()
    if "sentiment" in task:
        return sentiment_demo(text)
    if "priority" in task:
        return "High" if "unavailable" in text else "Low"
    return "Suggested rewrite: Please share the project file at your earliest convenience."

# Display the constructed prompt and response for every example
print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Constructed prompt     :", construct_prompt(row))
    print("Demonstration response :", demo_response(row))

print("\nDemonstration completed. Responses use Python rules, not a live LLM.")
