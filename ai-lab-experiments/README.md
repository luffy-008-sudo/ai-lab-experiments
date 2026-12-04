# AI Lab Experiments 8 – 13

Python programs for **Exploration in Artificial Intelligence (CS6102)**, Experiments 8 to 13, ready to run locally in VS Code.

| No. | Experiment | Folder | Graphs |
|---|---|---|---|
| 8 | Data Cleaning, EDA and Visualization | `exp08_data_cleaning_eda` | 2 |
| 9 | Data Visualization Using Matplotlib | `exp09_data_visualization` | 4 |
| 10 | Prompt Design and Evaluation | `exp10_prompt_evaluation` | – |
| 11 | Role-Based, Zero-Shot, One-Shot and Few-Shot Prompting | `exp11_prompting_techniques` | – |
| 12 | Generation of Technical Content and Python Programs | `exp12_technical_content_generation` | – |
| 13 | AI-Powered Study Assistant | `exp13_study_assistant` | – |

Each folder contains:

```
expXX_name/
├── expXX_name.py            ← the program (run this)
├── experiment_XX_....csv    ← input file (must stay in the same folder)
└── sample_output/           ← expected output text and graphs, to compare with
```

---

## 1. One-time setup

### Install the tools

1. **Python 3.10 or newer**: <https://www.python.org/downloads/>
   On Windows, tick **"Add python.exe to PATH"** on the first installer screen.
2. **VS Code**: <https://code.visualstudio.com/>
3. In VS Code, open Extensions (`Ctrl+Shift+X`), search **Python** and install the one by **Microsoft**.
4. **Git** (only needed to clone): <https://git-scm.com/downloads>

Check in a terminal:

```bash
python --version        # Windows may need:  py --version
git --version
```

### Get the code

```bash
git clone https://github.com/luffy-008-sudo/ai-lab-experiments.git
cd ai-lab-experiments
code .
```

(Or download the ZIP from GitHub, extract it, and in VS Code choose **File → Open Folder**.)

### Create a virtual environment and install the libraries

Open the terminal in VS Code (**Terminal → New Terminal**, or `` Ctrl+` ``) and run:

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

When it is active, the prompt starts with `(.venv)`.
Then press `Ctrl+Shift+P` → **Python: Select Interpreter** → choose the one that shows `.venv`.

---

## 2. Run an experiment

**Option A: Run button**
Open the `.py` file and click **▶ Run Python File** (top right).

**Option B: terminal** (from the project folder, with `(.venv)` active)

```bash
python exp08_data_cleaning_eda/exp08_data_cleaning_eda.py
python exp09_data_visualization/exp09_data_visualization.py
python exp10_prompt_evaluation/exp10_prompt_evaluation.py
python exp11_prompting_techniques/exp11_prompting_techniques.py
python exp12_technical_content_generation/exp12_technical_content_generation.py
python exp13_study_assistant/exp13_study_assistant.py
```

The programs find their CSV file automatically, so you can run them from any folder.

### What to expect

| Exp | Notes |
|---|---|
| 8, 9 | Each graph opens in its own window. **Close the window to see the next one**; the program waits until you do. Graphs are also saved as PNG files in a `graphs/` folder next to the script. |
| 12 | Creates a folder `generated_technical_content/` with 10 files (5 `.py` templates + 5 notes). |
| 13 | Asks: `Enter a topic or concept to study:`. Type e.g. `neural networks` and press Enter. |

Compare your result with `sample_output/expected_output.txt` in the same folder.

---

## 3. Approach used in every program

1. Import the libraries (`pandas`, plus `matplotlib` for graphs).
2. Find the script's own folder with `Path(__file__).resolve().parent` and read the CSV from there.
3. Display the input data.
4. Process it (clean, group, score, build prompts, generate files or match keywords).
5. Print the results under `----- HEADINGS -----`, and draw the graphs where needed.

The only change from the Google Colab version is step 2: Colab used `files.upload()`, while here the CSV is read directly from the folder.

---

## 4. Common problems

| Error | Fix |
|---|---|
| `'python' is not recognized` | Use `py` instead of `python` on Windows, or reinstall Python with "Add to PATH" ticked. |
| `ModuleNotFoundError: No module named 'pandas'` | Activate the virtual environment, then `pip install -r requirements.txt`. Check the interpreter selected in VS Code is `.venv`. |
| `running scripts is disabled on this system` (PowerShell) | Run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again. |
| `FileNotFoundError: ...csv` | The CSV must stay in the same folder as its `.py` file, with the same name. |
| Program seems stuck after a graph | Close the graph window; the next one or the remaining output follows. |
| Exp 13 stops at a question | It is waiting for you to type a topic in the terminal. |
