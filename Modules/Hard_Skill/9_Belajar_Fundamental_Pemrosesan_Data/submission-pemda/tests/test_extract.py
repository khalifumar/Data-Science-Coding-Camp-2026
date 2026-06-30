import pytest
import pandas as pd
from unittest.mock import patch, Mock
from utils.extract import extract_data

@patch('utils.extract.requests.get')
def test_extract_data_success(mock_get):
    mock_response = Mock()
    mock_response.content = b'''
    <div class="collection-card">
        <h3 class="product-title">T-shirt 2</h3>
        <div class="price-container">$ 35.00</div>
        <div class="product-details">
            <p>Rating: \xe2\xad\x90 3.9 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Women</p>
        </div>
    </div>
    '''
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    df = extract_data("http://test.com")
    
    assert not df.empty
    assert len(df) == 1
    assert df.iloc[0]['Title'] == 'T-shirt 2'
    assert df.iloc[0]['Price'] == '$ 35.00'
    assert df.iloc[0]['Rating'] == 'Rating: ⭐ 3.9 / 5'
    
@patch('utils.extract.requests.get')
def test_extract_data_http_error(mock_get):
    mock_get.side_effect = Exception("HTTP Error")
    df = extract_data("http://test.com")
    assert df.empty
