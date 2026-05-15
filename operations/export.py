import pandas as pd
import csv
import os
from operations.base_operation import Operation

OUTPUT_DIR = "data/output"

class to_csv(Operation):
    def __init__(self, filename):
        super().__init__("to_csv")
        self.filename = filename

    def fit(self, dataframe, *args, **kwargs):
        self.data = dataframe
        return self

    def transform(self, dataframe, *args, **kwargs):
        filepath = os.path.join(OUTPUT_DIR, self.filename)
        if isinstance(self.data, pd.DataFrame):
            self.data.to_csv(filepath, index=False)
        else:
            with open(filepath, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(self.data)
        return self.data

class to_excel(Operation):
    def __init__(self, filename):
        super().__init__("to_excel")
        self.filename = filename

    def fit(self, dataframe, *args, **kwargs):
        self.data = dataframe
        return self

    def transform(self, dataframe, *args, **kwargs):
        filepath = os.path.join(OUTPUT_DIR, self.filename)
        if isinstance(self.data, pd.DataFrame):
            self.data.to_excel(filepath, index=True, engine='openpyxl')
        return self.data

class to_json(Operation):
    def __init__(self, filename):
        super().__init__("to_json")
        self.filename = filename

    def fit(self, dataframe, *args, **kwargs):
        self.data = dataframe
        return self

    def transform(self, dataframe, *args, **kwargs):
        filepath = os.path.join(OUTPUT_DIR, self.filename)
        if isinstance(self.data, pd.DataFrame):
            self.data.to_json(filepath, orient='records', lines=True, indent=4)
        return self.data