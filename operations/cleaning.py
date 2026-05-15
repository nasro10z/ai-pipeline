from base_operation import Operation
import numpy as np
import pandas as pd 


class remove_duplicates(Operation):
    def __init__(self, name="remove_duplicates"):
        super().__init__(name)

    def fit(self, dataframe, *args, **kwargs):
        # No fitting required for removing duplicates
        return self

    def transform(self, dataframe, *args, **kwargs):
        dataframe.drop_duplicates(inplace=True)
        self.data = dataframe
        return self.data
    
class drop_missing_values(Operation):
    def __init__(self, name="drop_missing_values"):
        super().__init__(name)
    
    def fit(self, dataframe, *args, **kwargs):
        #No fitting required for droping missing values (rows)
        return self
    def transform(self, dataframe, *args, **kwargs):
        self.data = dataframe.dropna(inplace=True)
        return self.data

class fix_types(Operation):
    def __init__(self, column_name, new_type, name="fix_types"):
        super().__init__(name)
        self.column_name = column_name
        self.new_type = new_type

    def fit(self, dataframe, *args, **kwargs):
        # No fitting required for fixing types
        return self

    def transform(self, dataframe, *args, **kwargs):
        dataframe[self.column_name] = dataframe[self.column_name].astype(self.new_type)
        return dataframe

class remove_outliers(Operation):
    def __init__(self, name="remove_outliers"):
        super().__init__(name)
        

    def fit(self, dataframe, *args, **kwargs):
        # No fitting required for removing outliers
        return self

    def transform(self, dataframe, *args, **kwargs):
        for col in dataframe.select_dtypes(include=[np.number]).columns:
            Q1 = dataframe[col].quantile(0.25)
            Q3 = dataframe[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            dataframe = dataframe[(dataframe[col] >= lower_bound) & (dataframe[col] <= upper_bound)]
        return dataframe
    

