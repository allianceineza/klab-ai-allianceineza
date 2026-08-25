
# klab-ai-allianceineza

Assignment 1: Python for AI Warm-Up, and Assignment 2: Data Wrangling and Exploratory Analysis — kLab AI Intensive.

## How to reproduce this work

### 1. Create and activate the virtual environment

python -m venv .venv

Windows (PowerShell): .venv\Scripts\Activate.ps1
Windows (Command Prompt): .venv\Scripts\activate.bat

### 2. Install dependencies

pip install -r requirements.txt

### 3. Run the smoke test

Open notebooks/day01_python_for_ai.ipynb and run the first code cell. It should print "all good".

### 4. Open the assignment notebooks

Open the notebooks/ folder in VS Code with the Python and Jupyter extensions installed, and select the .venv interpreter.

## Assignment 2: Dataset

**Dataset:** used and new car listings (car_data.csv)
**Source:** https://www.kaggle.com/datasets/georgejnr/used-and-new-cars-datasets
**License:** CC0: Public Domain

Loaded from data/raw/car_data.csv; cleaned and feature-engineered version saved to data/processed/car_data_cleaned.csv. See notebooks/day02_data_wrangling.ipynb for the full analysis and reports/weekend-a2-report.md for the written report.