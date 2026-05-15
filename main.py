import pandas as pd

from pipeline.pipeline import Pipeline
from config import pipeline_config

if __name__ == "__main__":
    # Load your dataset here
    df = pd.read_csv("data/raw/sample_data.csv")
    
    # Initialize and build the pipeline
    pipeline = Pipeline(pipeline_config)
    pipeline.build(pipeline_config)
    
    # Execute the pipeline
    processed_df = pipeline.execute(df)