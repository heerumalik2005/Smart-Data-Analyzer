# Mini Smart Data Analyzer

**Assignment 3 — 15 Marks**

A Python program that takes numerical data from the user, analyzes it with **NumPy**, and generates an AI-powered insight using the **Groq API**.

---

## Features

| Requirement | Done |
|---|---|
| Input validation — at least 10 numbers | ✅ |
| NumPy statistics (mean, median, max, min, sum) | ✅ |
| Array operations (sorted, above-mean filter) | ✅ |
| At least 3 separate functions | ✅ |
| Groq AI insight | ✅ |
| API key stored in `.env` (not in code) | ✅ |

---

## Project Structure

```
smart_data_analyzer/
├── analyzer.py          # Main program
├── requirements.txt     # Dependencies
├── .env.example         # Template — copy to .env and add your key
├── .gitignore           # Excludes .env from Git
├── screenshots/
│   ├── 01_input_and_validation.png
│   ├── 02_statistics_and_operations.png
│   ├── 03_ai_insight.png
│   └── 04_full_program_run.png
└── README.md
```

---

## Setup & Run

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd smart_data_analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure the API key
```bash
# Copy the example file
copy .env.example .env     # Windows
# OR
cp .env.example .env       # Linux / Mac

# Open .env and replace the placeholder with your real Groq API key
# Get a free key at: https://console.groq.com
```

Your `.env` file should look like:
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxx
```

### 4. Run the program
```bash
python analyzer.py
```

---

## Example Output

```
=======================================================
       MINI SMART DATA ANALYZER
=======================================================
Enter at least 10 numerical values (one per line).
Type 'done' when finished.

  Value 1: 23
  Value 2: 45
  ...
  Value 10: 11
  Value 11: done

  [OK] You entered 10 values:
       [23. 45. 12. 67. 89. 34. 56. 78. 90. 11.]

=======================================================
  [STATISTICS]
=======================================================
  Mean      : 50.5000
  Median    : 50.5000
  Maximum   : 90.0000
  Minimum   : 11.0000
  Sum       : 505.0000
=======================================================

  [>] Data in Ascending Order:
      [11. 12. 23. 34. 45. 56. 67. 78. 89. 90.]

  [^] Values Greater Than Mean (50.5000):
      [67. 89. 56. 78. 90.]

=======================================================
  [AI INSIGHT]  powered by Groq
=======================================================
The dataset has a mean and median both at 50.5 ...
=======================================================

  Analysis complete. Thank you!
```

---

## Screenshots

### Input & Validation
![Input and Validation](screenshots/01_input_and_validation.png)

### Statistics & Array Operations
![Statistics](screenshots/02_statistics_and_operations.png)

### AI Insight
![AI Insight](screenshots/03_ai_insight.png)

### Full Program Run
![Full Run](screenshots/04_full_program_run.png)

---

## How It Works

The program is organized into **3 functions**:

1. **`get_user_data()`** — Prompts the user one value at a time. Rejects non-numeric input and enforces the 10-value minimum.

2. **`calculate_statistics(data)`** — Uses NumPy to compute mean, median, max, min, and sum. Also shows the data sorted ascending and all values above the mean.

3. **`get_ai_insight(stats)`** — Builds a prompt with the calculated statistics and sends it to the Groq API (`llama3-8b-8192` model). Returns a plain-English explanation of the data.

The API key is loaded via `python-dotenv` from a `.env` file — it is never written in the code.

---

## Dependencies

```
numpy
python-dotenv
groq
```

---

## Important

- Do **not** commit your `.env` file — it is listed in `.gitignore`.
- The `.env.example` file shows the format without exposing a real key.
- Get a free Groq API key at [console.groq.com](https://console.groq.com).
