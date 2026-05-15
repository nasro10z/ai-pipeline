class Operation:
    def __init__(self, name, dataframe=None):
        self.name = name
        self.is_split = False
        self.dataframe = dataframe
    def __str__(self):
        return f"Operation: {self.name}"
    def fit(self, *args, **kwargs):
        raise NotImplementedError("Subclasses must implement this method")
    def transform(self, *args, **kwargs):
        raise NotImplementedError("Subclasses must implement this method")
    def fit_transform(self, *args, **kwargs):
        self.fit(*args, **kwargs)
        return self.transform(*args, **kwargs)

