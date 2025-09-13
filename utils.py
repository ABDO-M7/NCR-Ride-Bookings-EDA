import pandas as pd

def check_missing(df: pd.DataFrame) -> pd.DataFrame:

    missing_df = df.isna().sum().reset_index(name='Missing#')
    missing_df = missing_df[ missing_df['Missing#'] > 0 ]
    missing_df['Missing%'] = missing_df['Missing#'] *100 / len(df)
    missing_df.rename({'index':'Feature'}, axis=1, inplace=True)

    return missing_df

