from sales_analyzer.data_loader import DataLoader
from sales_analyzer.data_cleaner import DataCleaner
from sales_analyzer.analyzer import SalesAnalyzer
from sales_analyzer.visualizer import Visualizer
from sales_analyzer.reporter import Reporter

FILE_PATH = "data/raw/sales_data.csv"

def main():
    loader = DataLoader(FILE_PATH)
    df = loader.load_csv()

    cleaner = DataCleaner(df)
    df = cleaner.clean()

    analyzer = SalesAnalyzer(df)
    stats = analyzer.basic_stats()
    print("\nBASIC STATISTICS")
    for k, v in stats.items():
        print(f"{k}: {v}")

    print("\nTop Products:")
    print(analyzer.top_products())

    visualizer = Visualizer(df)
    visualizer.create_charts()

    reporter = Reporter(df)
    reporter.generate_excel_report()

if __name__ == "__main__":
    main()