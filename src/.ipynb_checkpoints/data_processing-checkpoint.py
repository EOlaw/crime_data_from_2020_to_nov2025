## **src/data_processing.py**

import pandas as pd

def load_data(file_path):
    """Load crime dataset CSV"""
    df = pd.read_csv(file_path)
    return df

def clean_data(df):
    """Basic cleaning: rename columns, parse dates, drop duplicates"""
    df = df.copy()
    # Standardize column names
    df.columns = [c.strip().replace(" ", "_").lower() for c in df.columns]
    # Convert dates to datetime
    df['data_rptd'] = pd.to_datetime(df['date_rptd'], errors='coerce')
    df['date_occ'] = pd.to_datetime(df['date_occ'], errors='coerce')
    # Convert LAT/LON to numeric
    df['lat'] = pd.to_numeric(df['lat'], errors='coerce')
    df['lon'] = pd.to_numeric(df['lon'], errors='coerce')
    # Drop duplicates
    df = df.drop_duplicates(subset=['dr_no'])
    return df