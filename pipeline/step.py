from operations.base_operation import Operation
import operations as ops
from registry import operations_registry

class Step():
    def __init__(self, operation_name, params):
        if operation_name in operations_registry:
            if operation_name.contains("split"):
                self.operation = operations_registry[operation_name](**params)
                self.operation.is_split = True
            else:
                self.operation = operations_registry[operation_name](**params)
                self.operation.is_split = False
            self.name = operation_name
        else:
            raise ValueError(f"Operation '{operation_name}' not found in registry.")
    
    def execute(self, dataframe):
        return self.operation.fit_transform(dataframe)


        
