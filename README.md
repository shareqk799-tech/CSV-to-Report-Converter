# CSV to Report Converter

A desktop GUI application (PyQt5) that imports any CSV file, lets the user
choose which columns to analyze, and generates a clean, formatted summary
report — automatically computing statistics for both numeric and text
columns.

## Student Details

| Field         | Value |
|---------------|-------|
| **Name**      | Shareq khan |
| **Reg No**    | Mtech-PY26013 |
| **Phase**     | Phase 2 — Intermediate Python |
| **Week**      | Week 2 |
| **Topic**     | File Handling + Functions |
| **GUI Framework** | PyQt5 |
| **Difficulty**| Beginner |

## Problem Statement

> Build a GUI that imports any CSV, lets the user pick columns, and
> generates a formatted summary report file.

## Features

- 📂 **Load any CSV file** through a native file picker.
- 👀 **Data preview** — first 20 rows shown in a table before you commit to anything.
- ☑️ **Pick exactly the columns** you want summarized, via checkboxes.
- 🧮 **Automatic statistics**:
  - Numeric columns → count, minimum, maximum, average, total.
  - Text columns → count, number of unique values, most common value.
- 📝 **Formatted report preview** inside the app.
- 💾 **Save the report** as a plain `.txt` file anywhere on disk.
- ✅ Core logic is fully unit-tested and decoupled from the GUI.

## Dataset Used

This project ships with a **real dataset from Kaggle** so the app can be
demoed immediately without hunting for a CSV:

- **Dataset:** [Students Performance in Exams](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)
- **File:** `data/StudentsPerformance.csv` (1,000 student records — gender,
  parental education, test preparation, and math/reading/writing scores)
- The app is not limited to this file — click **Load CSV File** and point it
  at any CSV, and it will build the column list and report dynamically.

## Project Structure

```
CSV-to-Report-Converter/
├── main.py                     # PyQt5 GUI (entry point)
├── core/
│   ├── csv_handler.py          # File Handling functions (load/save/filter)
│   └── report_generator.py     # Functions that compute stats & build report text
├── data/
│   └── StudentsPerformance.csv # Real Kaggle dataset (sample data)
├── reports/
│   └── sample_output_report.txt# Example report generated from the sample data
├── tests/
│   └── test_core.py            # Unit tests for the non-GUI logic
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works (Phase 2 concepts used)

- **File Handling** — `csv.DictReader` reads any CSV; reports are written
  back to disk with plain file I/O (`core/csv_handler.py`).
- **Functions** — every operation (loading, type-detection, filtering,
  summarizing, formatting, saving) is a small, single-purpose, reusable
  function, kept separate from the GUI so it can be unit-tested on its own.

## Getting Started

### 1. Clone / download this repository

```bash
git clone <your-repo-url>
cd CSV-to-Report-Converter
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
python main.py
```

### 4. Try it out

1. Click **Load CSV File** and select `data/StudentsPerformance.csv`
   (or any CSV of your own).
2. Check the columns you want in the report.
3. Click **Generate Report** to preview it.
4. Click **Save Report As...** to export it as a `.txt` file.

## Running the Tests

The core logic (no GUI required) is covered by unit tests:

```bash
python -m unittest tests/test_core.py -v
```

## Sample Output

See [`reports/sample_output_report.txt`](reports/sample_output_report.txt)
for a real report generated from the included Kaggle dataset.

## Grading Alignment (100-Point Rubric)

| Criteria             | Points | How this project addresses it |
|-----------------------|:------:|--------------------------------|
| Solves Real Problem   | 30 | Converts any raw CSV into a readable, shareable summary report |
| Phase 2 Concept       | 25 | File Handling (`csv` module, read/write) + modular Functions |
| GUI Functionality     | 25 | PyQt5 GUI: load, preview, select, generate, save — no crashes on empty/missing input |
| Code Quality          | 15 | Separated GUI (`main.py`) from logic (`core/`), docstrings throughout |
| Testing               | 5  | `tests/test_core.py` covers loading, type detection, filtering, and report building |

## Author

**Shareq khan** — Mtech-PY26013
Built as part of the M-Tech Python Programming course, Phase 2, Week 2.
