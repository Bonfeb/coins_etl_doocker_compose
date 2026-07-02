from extract import extract_data
from transform import transform_data
from load import load_data

def main():
    raw_data = extract_data()
    df = transform_data(raw_data)
    load_data(df)

if __name__ == "__main__":
    main()