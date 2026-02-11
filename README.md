# 📊 Sales Data Pipeline

This project demonstrates a complete data engineering pipeline using Python, pandas and matplotlib. It ingests, cleans, transforms, and summarizes monthly sales data, and automatically generates analytics and charts for easy interpretation.

---

## 📦 What This Pipeline Does

- ✅ **Ingestion**: Loads new CSV data from the `data/` folder.
- 🧹 **Cleaning**: Drops rows with missing or invalid values, checks data types, and ensures referential integrity against lookup tables.
- 🔁 **Transformation**: Calculates key metrics such as line totals, top products by revenue, and top customers by spend.
- 📊 **Serving**: Saves analytics tables and bar charts for business insights.
- 🚀 **Automation**: Tracks the last processed file to avoid duplicate runs.

---

## 🖋️ How to Run It

This pipeline is designed to run automatically on the **1st of each month**, processing the latest sales CSV in the `data/` folder (e.g., `orders_2025_12.csv`), which is a raw file showing orders for the previous month.

In a real deployment, this would be triggered by a scheduler (like cron or Airflow), but here it runs locally for demonstration.

For local testing or manual runs, you can also trigger it with:

```bash
source venv/bin/activate
python run_pipeline.py
```

---

## 🗂️ Output Structure

At the command line, the console output will look something like this:

![cli output](./cli_example.png)

This log gives a step-by-step breakdown of the process: ingestion, cleaning (with row-level diagnostics), transformation, and analytics generation.

Each successful run also creates a new monthly subfolder inside the `insights/` directory, named after the file’s date (e.g., 2025_11/).

```
insights/
└── 2025_11/
    ├── orders_ingested.csv
    ├── orders_clean.csv
    ├── orders_dropped.csv
    ├── top_products.csv
    ├── top_customers.csv
    ├── top_products.png
    └── top_customers.png
```

- **CSV Files**: Cleaned data and analytics tables.  
- **PNG Charts**: Visuals showing top products and customers.

![Top Products](./insights/2025_11/top_products.png)  
*Figure: Top 3 Products by Revenue (example output)*  

![Top Customers](./insights/2025_11/top_customers.png)  
*Figure: Top 3 Customers by Spend (example output)*

---