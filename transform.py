import pandas as pd
from extract import extract_data

def transform_data(data):
    try:
        data = extract_data(data)
        df = pd.DataFrame(data).head(20)

        df.columns
        df.info()
        df.isnull().sum()

        df.rename(columns={'quotes.USD.price': 'price', 'quotes.USD.volume_24h': 'volume_24h', 'quotes.USD.market_cap': 'market_cap', 'quotes.USD.market_cap_24h': 'market_cap_24h', 'quotes.USD.percent_change_24h': 'percent_change_24h', 'quotes.USD.ath_price': 'ath_price', 'quotes.USD.market_cap_change_24h': 'market_cap_change_24h'}, inplace=True)

        df.drop(columns=['quotes.USD.volume_24h_change_24h', 'quotes.USD.percent_change_15m', 'quotes.USD.percent_change_30m', 'quotes.USD.percent_change_1h', 'quotes.USD.percent_change_6h', 'quotes.USD.percent_change_12h', 'quotes.USD.percent_change_7d', 'quotes.USD.percent_change_30d', 'quotes.USD.percent_change_1y', 'quotes.USD.percent_from_price_ath', 'quotes.USD.ath_date'], inplace=True)

        df['last_updated'] = pd.to_datetime(df['last_updated'])
        df['first_data_at'] = pd.to_datetime(df['first_data_at'])
        
        return df
    
    except Exception as e:
        return None, f"Error transforming data to dataframe! Error: {e}"