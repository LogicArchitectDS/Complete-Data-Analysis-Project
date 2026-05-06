import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

DATA_FILE = 'data/sales_data.csv'
VISUALS_DIR = 'visualizations'
REPORT_DIR = 'report'

def setup_environment():
    for directory in [VISUALS_DIR, REPORT_DIR]:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created missing directory: {directory}/")

def load_and_clean_data(filepath):
    try:
        df = pd.read_csv(filepath)
        print(f"Data loaded successfully: {len(df)} rows found.")
        df.columns = df.columns.str.strip().str.title()
        if 'Total_Sales' in df.columns:
            initial_len = len(df)
            df = df.dropna(subset=['Total_Sales'])
            dropped = initial_len - len(df)
            if dropped > 0:
                print(f"Cleaned {dropped} rows with missing 'Total_Sales'.")
        if 'Product' in df.columns:
            df['Product'] = df['Product'].fillna('Unknown')
            
        return df
    except FileNotFoundError:
        print(f"Error: '{filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Critical Error during data loading: {e}")
        sys.exit(1)

def generate_visualizations(df):
    sns.set_theme(style="whitegrid")
    if 'Product' in df.columns and 'Total_Sales' in df.columns:
        plt.figure(figsize=(10, 6))
        sales_by_product = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False).head(10)
        sns.barplot(x=sales_by_product.values, y=sales_by_product.index, hue=sales_by_product.index, legend=False, palette="viridis")
        plt.title('Top Products by Revenue')
        plt.xlabel('Total Sales (Revenue)')
        plt.ylabel('Product Category')
        plt.tight_layout()
        plt.savefig(f'{VISUALS_DIR}/revenue_by_product.png')
        plt.close()
        print("Generated: Bar Chart (revenue_by_product.png)")
    if 'Date' in df.columns and 'Total_Sales' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df_clean_dates = df.dropna(subset=['Date'])
        daily_sales = df_clean_dates.groupby('Date')['Total_Sales'].sum().reset_index()
        
        plt.figure(figsize=(12, 5))
        sns.lineplot(data=daily_sales, x='Date', y='Total_Sales', marker='o', color='#3366FF')
        plt.title('E-commerce Revenue Trend Over Time')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'{VISUALS_DIR}/revenue_trend.png')
        plt.close()
        print("Generated: Line Chart (revenue_trend.png)")
        
    elif 'Quantity' in df.columns and 'Total_Sales' in df.columns:
        plt.figure(figsize=(8, 6))
        sns.scatterplot(data=df, x='Quantity', y='Total_Sales', hue='Product', palette="deep", alpha=0.7)
        plt.title('Sales Volume vs. Revenue')
        plt.tight_layout()
        plt.savefig(f'{VISUALS_DIR}/volume_vs_revenue_scatter.png')
        plt.close()
        print("Generated: Scatter Plot (volume_vs_revenue_scatter.png)")

def generate_report(df):
    if 'Total_Sales' not in df.columns:
        print("Cannot generate report: Missing 'Total_Sales' column.")
        return

    total_revenue = df['Total_Sales'].sum()
    avg_order = df['Total_Sales'].mean()
    
    top_product = "N/A"
    if 'Product' in df.columns:
        top_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
    
    report_content = f"""# E-Commerce Sales Analysis Report

## Executive Summary
This automated report outlines the core financial metrics extracted from the e-commerce dataset.

## Key Metrics
* **Total Gross Revenue:** ₹{total_revenue:,.2f}
* **Average Order Value (AOV):** ₹{avg_order:,.2f}
* **Top Performing Product:** {top_product}

## Visual Insights
Please refer to the `visualizations/` directory for graphical representations of the data:
1. `revenue_by_product.png`: Illustrates the concentration of revenue across product categories.
2. Secondary Chart: Evaluates either time-series trends (if temporal data was present) or volume-to-revenue ratios.

*Generated automatically via Data Analysis Pipeline.*
"""
    with open(f'{REPORT_DIR}/analysis_summary.md', 'w', encoding='utf-8') as f:
        f.write(report_content)
    print("Generated: Report (analysis_summary.md)")

def main():
    print("Starting Data Analysis Pipeline...")
    setup_environment()
    df = load_and_clean_data(DATA_FILE)
    generate_visualizations(df)
    generate_report(df)
    print("Pipeline execution complete.")

if __name__ == "__main__":
    main()