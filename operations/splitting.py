
from base_operation import Operation

class TrainTestSplit(Operation):
	"""
	Splits data into train and test sets.
	proportions: [train, test] (must sum to 1.0)
	"""
	def __init__(self, proportions=None, name="train_test_split"):
		super().__init__(name)
		if proportions is None:
			self.proportions = [0.8, 0.2]
		else:
			if len(proportions) != 2:
				raise ValueError("Need 2 proportions (train, test)")
			if not abs(sum(proportions) - 1.0) < 1e-6:
				raise ValueError("Proportions must sum to 1.0")
			self.proportions = proportions

	def fit(self, dataframe):
		self.dataframe = dataframe.sample(frac=1, random_state=42).reset_index(drop=True)
		total = len(self.dataframe)
		train_end = int(self.proportions[0] * total)
		self.indices = [train_end, total]
		return self

	def transform(self):
		df = self.dataframe
		train = df.iloc[:self.indices[0]]
		test = df.iloc[self.indices[0]:self.indices[1]]
		self
		return train, None, test  # For API compatibility: (train, val, test)

	def __str__(self):
		return f"Splitting data into train and test sets with proportions {self.proportions}"


class TrainValidateTestSplit(Operation):
	"""
	Splits data into train, validate, and test sets.
	proportions: [train, validate, test] (must sum to 1.0)
	"""
	def __init__(self, proportions=None, name="train_validate_test_split"):
		super().__init__(name)
		if proportions is None:
			self.proportions = [0.7, 0.15, 0.15]
		else:
			if len(proportions) != 3:
				raise ValueError("Need 3 proportions (train, validate, test)")
			if not abs(sum(proportions) - 1.0) < 1e-6:
				raise ValueError("Proportions must sum to 1.0")
			self.proportions = proportions

	def fit(self, dataframe):
		self.dataframe = dataframe.sample(frac=1, random_state=42).reset_index(drop=True)
		total = len(self.dataframe)
		train_end = int(self.proportions[0] * total)
		val_end = train_end + int(self.proportions[1] * total)
		self.indices = [train_end, val_end, total]
		return self

	def transform(self):
		df = self.dataframe
		train = df.iloc[:self.indices[0]]
		val = df.iloc[self.indices[0]:self.indices[1]]
		test = df.iloc[self.indices[1]:self.indices[2]]
		self.split = True
		return train, val, test

	def __str__(self):
		return f"Splitting data into train, validate, and test sets with proportions {self.proportions}"