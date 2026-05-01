import pandas as pd

def transform_data(data):
    df = pd.DataFrame(data)
    # Example transformation
    df = df.drop_duplicates()
    df = df[df['title'].notnull()]
    df["created_at"] = pd.Timestamp.now()
    
    return df
