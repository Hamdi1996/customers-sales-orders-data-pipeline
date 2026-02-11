import os
import matplotlib.pyplot as plt

def run(top_products, top_customers, output_folder):

    # Save top_products and top_customers to CSV
    top_products.to_csv(f"{output_folder}/top_products.csv", index=False)
    top_customers.to_csv(f"{output_folder}/top_customers.csv", index=False)
    print(f"📁 Saved analytics to: {output_folder}/top_products.csv and top_customers.csv")

    # Create bar chart for top products
    plt.figure(figsize=(8, 4))
    plt.bar(top_products["product_name"], top_products["total_revenue"], color='skyblue')
    plt.title("Top 3 Products by Revenue")
    plt.ylabel("Revenue")
    plt.tight_layout()
    products_chart_path = os.path.join(output_folder, "top_products.png")
    plt.savefig(products_chart_path)
    plt.close()
    print(f"📊 Chart saved to: {products_chart_path}")

    # Create bar chart for top customers
    plt.figure(figsize=(8, 4))
    plt.bar(top_customers["customer_name"], top_customers["total_spend"], color='orange')
    plt.title("Top 3 Customers by Spend")
    plt.ylabel("Total Spend")
    plt.tight_layout()
    customers_chart_path = os.path.join(output_folder, "top_customers.png")
    plt.savefig(customers_chart_path)
    plt.close()
    print(f"📊 Chart saved to: {customers_chart_path}")