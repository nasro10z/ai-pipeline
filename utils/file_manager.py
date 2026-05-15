import pandas as pd


class loader:
    def __init__(self, path):
        self.path = path

    def load(self):
        if self.path.endswith('.csv'):
            return pd.read_csv(self.path)
        elif self.path.endswith('.xlsx'):
            return pd.read_excel(self.path, engine='openpyxl')
        elif self.path.endswith('.json'):
            return pd.read_json(self.path, orient='records', lines=True)
        else:
            raise ValueError("Unsupported file format. Supported formats are: .csv, .xlsx, .json")