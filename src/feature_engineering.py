def create_features(df):
    features = df[['hour', 'day', 'weekday']]
    
    # Target = demand (count)
    demand = df.groupby(['hour', 'day', 'weekday']).size().reset_index(name='demand')

    return demand