from base_operation import Operation
import numpy as np
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

class DropColumns(Operation):
    def __init__(self, name="DropColumns"):
        super().__init__(name)

    def fit(self, dataframe, *args, **kwargs):
        # No fitting required for drop column
        return self

    def transform(self, dataframe, *args, **kwargs):
        for col in list(dataframe.columns):
            if dataframe[col].nunique() == 1:
                dataframe.drop(col, axis=1, inplace=True)
            elif dataframe[col].nunique() == len(dataframe):
                dataframe.drop(col, axis=1, inplace=True)
            elif dataframe[col].isnull().sum() > 0.5 * len(dataframe):
                dataframe.drop(col, axis=1, inplace=True)
        return dataframe

class BinaryEncoding(Operation):
    def __init__(self, column_name, name="BinaryEncoding"):
        super().__init__(name)
        self.column_name = column_name
        self.encoder = OrdinalEncoder()

    def fit(self, dataframe, *args, **kwargs):
        self.encoder.fit(dataframe[[self.column_name]])
        return self

    def transform(self, dataframe, *args, **kwargs):
        encoded_values = self.encoder.transform(dataframe[[self.column_name]])
        dataframe[self.column_name] = encoded_values
        return dataframe

class OneHotEncoding(Operation):
    def __init__(self, column_name, name="OneHotEncoding"):
        super().__init__(name)
        self.column_name = column_name
    
    def fit(self, dataframe, *args, **kwargs):
        self.nunique = dataframe[self.column_name].nunique()
        return self
    
    def transform(self, dataframe, *args, **kwargs):
        return pd.get_dummies(dataframe, columns=[self.column_name], dtype=float)

class OrdinalEncoding(Operation):
    def __init__(self, column_name, categories, name = "OrdinalEncoding"):
        super().__init__(name)
        self.column_name = column_name
        self.categories = list(categories)
        self.encoder = OrdinalEncoder(
            categories= self.categories
        )
    
    def fit(self, dataframe, *args, **kwargs):
        self.encoder.fit(dataframe[[self.column_name]])
        return self
    def transform(self, dataframe, *args, **kwargs):
        encoded_values = self.encoder.transform(dataframe[[self.column_name]])
        dataframe[self.column_name] = encoded_values.flatten()
        return dataframe

class Standardization(Operation):
    def __init__(self, column_name, name="Standardization"):
        super().__init__(name)
        self.column_name = column_name
        self.mean = None
        self.std = None

    def fit(self, dataframes:tuple, *args, **kwargs):
        if not self.is_split:
            raise ValueError("Standardization should be applied after splitting to avoid data leakage.")
        else:
            self.mean = dataframes[0][self.column_name].mean()
            self.std = dataframes[0][self.column_name].std()
        return self

    def transform(self, dataframes:tuple, *args, **kwargs):
        if not self.is_split:
            raise ValueError("Standardization should be applied after splitting to avoid data leakage.")
        else:
            transformed_dataframes = []
            for df in dataframes:
                if df is not None and self.column_name in df.columns:
                    df[self.column_name] = (df[self.column_name] - self.mean) / self.std
                    transformed_dataframes.append(df)
            return tuple(transformed_dataframes)

class MinMaxNormalization(Operation):
    def __init__(self, column_name, name="Min Max Normalization"):
        super().__init__(name)
        self.column_name = column_name
        self.min = None
        self.max = None
    
    def fit(self, dataframes:tuple, *args, **kwargs):
        if not self.is_split:
            raise ValueError("MinMaxNormalization should be applied after splitting to avoid data leakage.")
        else:
            self.min = dataframes[0][self.column_name].min()
            self.max = dataframes[0][self.column_name].max()
        return self
    
    def transform(self, dataframes:tuple, *args, **kwargs):
        if not self.is_split:
            raise ValueError("MinMaxNormalization should be applied after splitting to avoid data leakage.")
        else:
            transformed_dataframes = []
            for df in dataframes:
                if df is not None and self.column_name in df.columns:
                    df[self.column_name] = ((df[self.column_name] - self.min) / (self.max - self.min))
                    transformed_dataframes.append(df)
            return tuple(transformed_dataframes)
