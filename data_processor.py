import pandas as pd

def data_processor(data):
    df = pd.DataFrame(data, columns=[
        'id',
        'title', 
        'price', 
        'discountPercentage', 
        'description', 
        'category', 
        'rating', 
        'availabilityStatus'])
    df = df.rename(columns={"title": "name"})
    net_price = (( 1 - df['discountPercentage'].div(100) ) * df['price'] ).round(2)
    df = df.drop(columns=['price', 'discountPercentage'])
    df.insert(2, 'netPrice', net_price)
    return df