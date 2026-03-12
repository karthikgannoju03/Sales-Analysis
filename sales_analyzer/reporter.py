import pandas as pd

class Reporter:
    def __init__(self, df):
        self.df = df

    def generate_excel_report(self, path="data/reports/sales_report.xlsx"):
        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            self.df.to_excel(writer, sheet_name="Raw Data", index=False)

            summary = pd.DataFrame([{
                "Total Sales": self.df["total_amount"].sum(),
                "Average Order": self.df["total_amount"].mean(),
                "Total Orders": len(self.df),
            }])
            summary.to_excel(writer, sheet_name="Summary", index=False)

        print("Excel report generated.")