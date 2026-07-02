from transform import transform_data
from conn import conn_db

def load_data(df):
    df = transform_data(df)
    engine = conn_db()
    try:
        df.to_sql(
        "coinpaprika_coins",
        engine,
        if_exists='replace',
        index=False
    )
        return f"Coin data loaded to database successfully! {len(df)} rows inserted!"
    except Exception as e:
        return f"Error loading data to database. Error: {e}"