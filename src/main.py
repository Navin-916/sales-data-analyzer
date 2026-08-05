from analysis import (
    load_data,
    create_revenue_column,
    total_revenue,
    total_orders,
    average_order_value,
    top_selling_products,
    highest_revenue_product,
    sales_by_city,
    monthly_sales,
)

from report import generate_report


def main():
    file_path = input("Enter CSV file path: ")

    df = load_data(file_path)

    df = create_revenue_column(df)

    revenue = total_revenue(df)
    orders = total_orders(df)
    average = average_order_value(df)
    top_products = top_selling_products(df)
    highest_product = highest_revenue_product(df)
    city_sales = sales_by_city(df)
    monthly = monthly_sales(df)

    generate_report(
        revenue,
        orders,
        average,
        top_products,
        highest_product,
        city_sales,
        monthly,
    )

    print("\nSales Analysis Completed Successfully!")
    print("Report saved in reports/sales_summary.txt")


if __name__ == "__main__":
    main()