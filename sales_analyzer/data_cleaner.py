import numpy as np

class DataCleaner:
    def __init__(self, df):
        self.df = df

    def clean(self):
        if self.df is None:
            return None

        # Remove duplicates
        self.df.drop_duplicates(inplace=True)

        # Convert order_date
        if 'order_date' in self.df.columns:
            self.df['order_date'] = self.df['order_date'].astype('datetime64')

        # Handle missing values
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            self.df[col].fillna(self.df[col].median(), inplace=True)

        categorical_cols = self.df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            self.df[col].fillna(self.df[col].mode()[0], inplace=True)

        return self.df