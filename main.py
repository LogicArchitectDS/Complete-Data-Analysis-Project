import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
import sys

PROJECTS = {
    '1': {
        'name': 'Student Performance Analysis',
        'file': 'data/student_data.csv',
        'cols': ['Student_ID', 'Study_Hours', 'Math_Score', 'Reading_Score'],
        'metrics': ['Math_Score', 'Study_Hours']
    },
    '2': {
        'name': 'Weather Data Analysis',
        'file': 'data/weather_data.csv',
        'cols': ['Date', 'Temperature_C', 'Humidity', 'Rainfall_mm'],
        'metrics': ['Temperature_C', 'Rainfall_mm']
    },
    '3': {
        'name': 'Personal Expense Tracker',
        'file': 'data/expense_data.csv',
        'cols': ['Date', 'Category', 'Amount'],
        'metrics': ['Amount']
    },
    '4': {
        'name': 'E-commerce Sales Analysis',
        'file': 'data/sales_data.csv',
        'cols': ['Product', 'Quantity', 'Total_Sales'],
        'metrics': ['Total_Sales']
    }
}

def setup_environment():
    for directory in ['data', 'visualizations', 'report']:
        if not os.path.exists(directory):
            os.makedirs(directory)

def generate_mock_data(option_key):
    config = PROJECTS[option_key]
    filepath = config['file']
    
    if os.path.exists(filepath):
        return

    print(f"{filepath} not found. Generating realistic mock data...")
    np.random.seed(42)
    
    if option_key == '1':
        df = pd.DataFrame({
            'Student_ID': range(1, 101),
            'Study_Hours': np.random.uniform(1, 15, 100).round(1),
            'Math_Score': np.random.randint(40, 100, 100),
            'Reading_Score': np.random.randint(50, 100, 100)
        })
    elif option_key == '2':
        dates = pd.date_range(start='2023-01-01', periods=100)
        df = pd.DataFrame({
            'Date': dates,
            'Temperature_C': np.random.normal(25, 5, 100).round(1),
            'Humidity': np.random.randint(30, 90, 100),
            'Rainfall_mm': np.random.exponential(2, 100).round(1)
        })
    elif option_key == '3':
        categories = ['Groceries', 'Rent', 'Entertainment', 'Transport', 'Utilities']
        df = pd.DataFrame({
            'Date': pd.date_range(start='2023-01-01', periods=100),
            'Category': np.random.choice(categories, 100),
            'Amount': np.random.uniform(10, 500, 100).round(2)
        })
    elif option_key == '4':
        products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor']
        df = pd.DataFrame({
            'Product': np.random.choice(products, 100),
            'Quantity': np.random.randint(1, 5, 100),
            'Total_Sales': np.random.uniform(50, 2000, 100).round(2)
        })
    
    df.to_csv(filepath, index=False)
    print(f"Mock data generated at {filepath}")

def load_and_clean_data(config):
    filepath = config['file']
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    df = df.dropna(subset=config['metrics'])
    return df

def generate_visualizations(df, config):
    sns.set_theme(style="whitegrid")
    name = config['name']
    
    plt.figure(figsize=(10, 6))
    
    if 'Product' in df.columns or 'Student_ID' in df.columns:
        if 'Product' in df.columns:
            summary = df.groupby('Product')['Total_Sales'].sum()
            sns.barplot(x=summary.index, y=summary.values, hue=summary.index, legend=False, palette="viridis")
            plt.title('Revenue by Product')
            plt.ylabel('Total Sales')
        else:
            sns.scatterplot(data=df, x='Study_Hours', y='Math_Score', color='blue', alpha=0.7)
            plt.title('Study Hours vs Math Score')
    
    elif 'Date' in df.columns:
        if 'Category' in df.columns:
            summary = df.groupby('Category')['Amount'].sum()
            sns.barplot(x=summary.index, y=summary.values, hue=summary.index, legend=False, palette="magma")
            plt.title('Total Expenses by Category')
            plt.ylabel('Amount Spent')
        else:
            df['Date'] = pd.to_datetime(df['Date'])
            sns.lineplot(data=df, x='Date', y='Temperature_C', color='red')
            plt.title('Temperature Trend')
            plt.xticks(rotation=45)

    plt.tight_layout()
    chart_path = f'visualizations/{name.replace(" ", "_").lower()}_chart1.png'
    plt.savefig(chart_path)
    plt.close()
    print(f"Generated: {chart_path}")

def generate_report(df, config):
    main_metric = config['metrics'][0]
    total = df[main_metric].sum()
    avg = df[main_metric].mean()
    
    report_content = f"# {config['name']} - Automated Report\n\n## Data Overview\n* **Total Records Processed:** {len(df)}\n* **Primary Metric Analyzed:** {main_metric}\n\n## Key Statistics\n* **Sum/Total of {main_metric}:** {total:,.2f}\n* **Average of {main_metric}:** {avg:,.2f}\n* **Maximum Recorded {main_metric}:** {df[main_metric].max():,.2f}\n\n## Visual Insights\nCheck the `visualizations/` folder for graphical trends specific to this dataset.\n\n*Report generated programmatically via Data Analysis Pipeline.*\n"
    
    report_path = f'report/{config["name"].replace(" ", "_").lower()}_report.md'
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    print(f"Generated: {report_path}")

def display_menu():
    print("\n" + "="*40)
    print("UNIFIED DATA ANALYSIS PIPELINE")
    print("="*40)
    for key, value in PROJECTS.items():
        print(f"[{key}] {value['name']}")
    print("[0] Exit")
    print("="*40)
    
    while True:
        choice = input("Select an analysis project (0-4): ").strip()
        if choice in ['0', '1', '2', '3', '4']:
            return choice
        print("Invalid input. Please enter a number between 0 and 4.")

def main():
    setup_environment()
    
    while True:
        choice = display_menu()
        if choice == '0':
            print("Exiting program. Goodbye!")
            sys.exit(0)
            
        print(f"\nInitializing {PROJECTS[choice]['name']}...")
        config = PROJECTS[choice]
        
        generate_mock_data(choice)
        df = load_and_clean_data(config)
        generate_visualizations(df, config)
        generate_report(df, config)
        
        print("\nAnalysis Complete. Check the 'visualizations' and 'report' folders.")
        input("Press Enter to return to the main menu...")

if __name__ == "__main__":
    main()