import pandas as pd
from utils.transform import transform_data

def test_transform_data_success():
    data_mentah = pd.DataFrame([{
        'Title': 'T-shirt 2',
        'Price': '$ 35', 
        'Rating': 'Rating: ⭐ 3.9 / 5',
        'Colors': '3 Colors',
        'Size': 'Size: M',
        'Gender': 'Gender: Women'
    },
    {
        'Title': 'Unknown Product', 
        'Price': '$ 10.00',
        'Rating': 'Rating: ⭐ Invalid Rating / 5',
        'Colors': '5 Colors',
        'Size': 'Size: L',
        'Gender': 'Gender: Men'
    },
    {
        'Title': 'Pants 16', 
        'Price': 'Price Unavailable', 
        'Rating': 'Rating: Not Rated',
        'Colors': '8 Colors',
        'Size': 'Size: S',
        'Gender': 'Gender: Men'
    }])

    data_bersih = transform_data(data_mentah)
    
    assert len(data_bersih) == 1
    assert data_bersih.iloc[0]['Title'] == 'T-shirt 2'
    assert data_bersih.iloc[0]['Price'] == 560000
    assert data_bersih.iloc[0]['Rating'] == 3.9
    assert data_bersih.dtypes['Rating'] == 'float64'
    assert data_bersih.iloc[0]['Colors'] == 3
    assert data_bersih.dtypes['Colors'] == 'int64'
    assert data_bersih.iloc[0]['Size'] == 'M'
    assert data_bersih.dtypes['Size'] == 'string'
    assert data_bersih.iloc[0]['Gender'] == 'Women'
    assert data_bersih.dtypes['Gender'] == 'string'
    assert 'timestamp' in data_bersih.columns

def test_transform_empty_data():
    data_mentah = pd.DataFrame()
    data_bersih = transform_data(data_mentah)
    assert data_bersih.empty
