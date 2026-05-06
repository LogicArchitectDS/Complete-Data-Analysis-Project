# E-Commerce Data Analysis Pipeline

## Project Overview
This project demonstrates a complete, automated data analysis pipeline tailored for e-commerce data. It systematically ingests raw sales data, performs rigorous data cleaning, conducts exploratory data analysis (EDA), and outputs both visual and textual business insights.

## Pipeline Architecture
The system is built on a robust extraction and processing model:
1. **Extraction (Load):** Safely reads CSV data, featuring strict `try-except` blocks to prevent crashes on missing files.
2. **Transformation (Clean):** Standardizes column nomenclature, systematically handles `NaN` values, and purges corrupted financial rows without halting execution.
3. **Visualization:** Utilizes `seaborn` and `matplotlib` to generate multi-dimensional charts. The pipeline dynamically assesses available columns (e.g., checking for temporal data) to determine the optimal chart logic.
4. **Reporting:** Automatically compiles calculated KPIs (Total Revenue, AOV, Top Movers) into a structured markdown document.

## Repository Structure
* `/data`: Directory containing the raw input data (`sales_data.csv`).
* `/visualizations`: Output destination for generated charts (`.png` format).
* `/report`: Output destination for the automated insights document.
* `main.py`: The execution script driving the pipeline.
* `requirements.txt`: Virtual environment dependencies.

## Execution Instructions
1. Initialize a virtual environment (recommended).
2. Install dependencies: `pip install -r requirements.txt`
3. Execute the pipeline: `python main.py`
4. Review the outputs generated in the `visualizations/` and `report/` folders.