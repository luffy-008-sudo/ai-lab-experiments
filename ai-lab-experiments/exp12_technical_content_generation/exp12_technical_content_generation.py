# Experiment 12: AI-Assisted Generation of Technical Content and Python Programs
import pandas as pd
from pathlib import Path

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Read the task specifications
df = pd.read_csv(BASE_DIR / "experiment_12_technical_generation.csv")

# Predefined Python code template for each topic
templates = {
"CSV Data Analysis": '''import pandas as pd
def column_average(filename, column):
    data = pd.read_csv(filename)
    if column not in data.columns:
        raise ValueError("Column not found")
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    return round(values.mean(), 2)
''',
"Temperature Conversion": '''def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")
    return round((celsius * 9 / 5) + 32, 2)
''',
"Password Validation": '''def check_password(password):
    checks = {"Minimum 8 characters": len(password) >= 8,
              "Uppercase": any(c.isupper() for c in password),
              "Lowercase": any(c.islower() for c in password),
              "Digit": any(c.isdigit() for c in password),
              "Special character": any(not c.isalnum() for c in password)}
    for rule, passed in checks.items():
        print(rule, ":", "Pass" if passed else "Fail")
    return all(checks.values())
''',
"List Statistics": '''def list_statistics(values):
    if not values:
        raise ValueError("List cannot be empty")
    return {"minimum": min(values), "maximum": max(values),
            "range": max(values) - min(values)}
''',
"Text Analysis": '''import string
def analyze_text(text):
    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()
    return {"total_words": len(words), "unique_words": len(set(words))}
'''
}

# Create a folder to store the generated files
output_dir = BASE_DIR / "generated_technical_content"
output_dir.mkdir(exist_ok=True)

# Generate an explanation and a program file for every task
print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
for _, row in df.iterrows():
    explanation = (f"Topic: {row['Topic']}\nAudience: {row['Audience']}\n"
                   f"Task: {row['Task_Description']}\nRequirements: {row['Requirements']}\n"
                   "Approach: validate inputs, process data and present a clear result.")
    file_name = row["Task_ID"].lower()
    # Save the code template and the explanation as separate files
    (output_dir / f"{file_name}.py").write_text(templates[row["Topic"]], encoding="utf-8")
    (output_dir / f"{file_name}_notes.txt").write_text(explanation, encoding="utf-8")
    print(f"\nTask ID: {row['Task_ID']}")
    print(explanation)
    print("Saved:", f"{file_name}.py", "and", f"{file_name}_notes.txt")

# Display the total number of files created
print("\nTotal generated files:", len(list(output_dir.iterdir())))
print("Template-based generation completed. No external LLM is called.")
