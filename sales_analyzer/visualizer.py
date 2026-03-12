import matplotlib.pyplot as plt
import os

class Visualizer:
    def __init__(self, df):
        self.df = df

    def create_charts(self, output_dir="data/reports"):
        os.makedirs(output_dir, exist_ok=True)

        # Monthly Trend
        self.df["month"] = self.df["order_date"].dt.to_period("M")
        monthly = self.df.groupby("month")["total_amount"].sum()

        plt.figure()
        monthly.plot(kind="line", marker="o")
        plt.title("Monthly Sales Trend")
        plt.xlabel("Month")
        plt.ylabel("Total Sales")
        plt.tight_layout()
        plt.savefig(f"{output_dir}/monthly_trend.png")
        plt.close()

        # Category Sales
        category = self.df.groupby("category")["total_amount"].sum()
        plt.figure()
        category.plot(kind="bar")
        plt.title("Sales by Category")
        plt.tight_layout()
        plt.savefig(f"{output_dir}/category_sales.png")
        plt.close()

        print("Charts saved in reports folder.")