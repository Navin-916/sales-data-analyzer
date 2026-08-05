from datetime import datetime


def generate_report(
    total_revenue,
    total_orders,
    average_order_value,
    top_selling_products,
    highest_revenue_product,
    sales_by_city,
    monthly_sales,
):
    with open(
        "reports/sales_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("Sales Analysis Report\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Generated On        : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")

        file.write(f"Total Revenue       : ₹{total_revenue:,.2f}\n")
        file.write(f"Total Orders        : {total_orders}\n")
        file.write(f"Average Order Value : ₹{average_order_value:,.2f}\n\n")

        file.write("Top Selling Products\n")
        file.write("-" * 40 + "\n")

        for product, qty in top_selling_products.items():
            file.write(f"{product:<15} : {qty}\n")

        file.write("\n")

        file.write("Highest Revenue Product\n")
        file.write("-" * 40 + "\n")

        for product, revenue in highest_revenue_product.items():
            file.write(f"{product:<15} : ₹{revenue:,.2f}\n")

        file.write("\n")

        file.write("Sales by City\n")
        file.write("-" * 40 + "\n")

        for city, revenue in sales_by_city.items():
            file.write(f"{city:<15} : ₹{revenue:,.2f}\n")

        file.write("\n")

        file.write("Monthly Sales\n")
        file.write("-" * 40 + "\n")

        for month, revenue in monthly_sales.items():
            file.write(f"{month:<15} : ₹{revenue:,.2f}\n")

        file.write("\n")