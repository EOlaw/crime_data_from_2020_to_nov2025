def add_time_features(df):
    """Extract year, month, weekday from date_occ"""
    df['occ_year'] = df['date_occ'].dt.year
    df['occ_year'] = df['date_occ'].dt.month
    df['occ_day'] = df['date_occ'].dt.day_name()
    return df

def crime_type_distribution(df):
    """Return crime type frequency"""
    return df['crm_cd_desc'].value_counts()