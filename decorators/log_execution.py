
def logging_execution(func):
    def wrapper(*args, **kwargs):
        print(f"Executing {func.__name__}...")
        result = func(*args, **kwargs)
        result_shape = result.shape if hasattr(result, 'shape') else 'N/A'
        print(f"Finished executing {func.__name__}. Result shape: {result_shape}")
        return result
    return wrapper