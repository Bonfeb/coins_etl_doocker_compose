import requests

def extract_data():
    coin_ids = [
    "btc-bitcoin",
    "eth-ethereum",
    "sol-solana",
    "xrp-xrp",
    "doge-dogecoin",
    "ada-cardano",
    "trx-tron"
    ]
    coins = []
    for coin_id in coin_ids:
        try:
            url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}?quotes=USD"
            response = requests.get(url)
            if response.status_code == 200:
                coins.append(response.json())
            return coins
        except Exception as e:
            return None, f"Error extracting data from API! Error: {e}"