# Unified Multi-Domain Data Analysis Pipeline

## Project Overview
This project is a comprehensive, interactive Command-Line Application (CLI) designed to process, analyze, and visualize data across four distinct domains. Rather than relying on a static script, this application allows the user to dynamically select their desired analytical pipeline at runtime. 

## Key Technical Features
* **Interactive CLI Menu:** Users can choose between Student Performance, Weather Data, Expense Tracking, or E-commerce Sales.
* **Auto-Mocking Engine:** If a required dataset (CSV) is missing from the `data/` directory, the system automatically utilizes `numpy` to generate statistically realistic synthetic data to ensure the pipeline never crashes.
* **Dynamic Visualization:** The script evaluates the selected dataset's schema and automatically applies the correct chart types (e.g., Time-Series Line Charts for Weather, Categorical Bar Charts for E-commerce).
* **Automated Markdown Reporting:** Generates distinct, UTF-8 encoded metric summaries based on the active dataset.

## Available Pipelines
1. **Student Performance:** Analyzes the correlation between study hours and exam scores.
2. **Weather Data:** Tracks temperature and rainfall trends over time.
3. **Personal Expense Tracker:** Categorizes spending habits.
4. **E-commerce Sales Analysis:** Identifies revenue drivers and product volume.

## How to Run
1. Ensure you have Python 3.x installed.
2. Install the necessary dependencies:
   ```bash
   pip install -r requirements.txt