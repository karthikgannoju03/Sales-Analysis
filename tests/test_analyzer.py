import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from sales_analyzer.analyzer import SalesAnalyzer

def test_basic_stats():
    data = {
        "total_amount": [100, 200, 300],
        "customer_id": [1, 2, 1]
    }
    df = pd.DataFrame(data)
    analyzer = SalesAnalyzer(df)

    stats = analyzer.basic_stats()
    assert stats["total_sales"] == 600
    assert stats["unique_customers"] == 2