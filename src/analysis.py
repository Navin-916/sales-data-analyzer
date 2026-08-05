import pandas as pd


def load_data(file_path):
    """
    Load the sales CSV file.
    """

    df = pd.read_csv(file_path)

    return df
def create_revenue_column(df):
    """
    Create a Revenue column.
    """

    df["Revenue"] = df["Quantity"] * df["Price"]

    return df
def total_revenue(df):
    total_revenue = df["Revenue"].sum()
    return total_revenue
def total_orders(df):
    total_orders = len(df["OrderID"])
    return total_orders
def average_order_value(df):
    average_order_value = df["Revenue"].mean()
    return average_order_value
def top_selling_products(df):
    top_selling=(
        df.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )
    return top_selling
def highest_revenue_product(df):
    high_rev_product=(
        df.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    return high_rev_product.iloc[:1]
def sales_by_city(df):
    sales_city=(
        df.groupby("City")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    return sales_city
def monthly_sales(df):
    df["Date"]=pd.to_datetime(df["Date"])
    df["Month"]=df["Date"].dt.month_name()
    monthly=(
        df.groupby("Month")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    return monthly