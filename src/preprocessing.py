def load_data(path):
    import pandas as pd
    df = pd.read_csv(path)

    # Apply only if column exists
    if 'week' in df.columns:
        df['week'] = pd.to_datetime(df['week'])
        df = df.sort_values('week')

    return df