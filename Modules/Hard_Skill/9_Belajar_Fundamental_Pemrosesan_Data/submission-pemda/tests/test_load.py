import pandas as pd
from unittest.mock import patch, MagicMock
from utils.load import save_to_csv, save_to_postgres, save_to_gsheets

@patch('utils.load.pd.DataFrame.to_csv')
def test_save_to_csv(mock_to_csv):
    df = pd.DataFrame([{'Title': 'T-shirt'}])
    save_to_csv(df, 'test.csv')
    mock_to_csv.assert_called_once_with('test.csv', index=False)

@patch('utils.load.create_engine')
@patch('utils.load.pd.DataFrame.to_sql')
def test_save_to_postgres(mock_to_sql, mock_create_engine):
    df = pd.DataFrame([{'Title': 'T-shirt'}])
    save_to_postgres(df, 'postgresql://fake')
    mock_create_engine.assert_called_once()
    mock_to_sql.assert_called_once()

@patch('utils.load.os.path.exists')
@patch('utils.load.service_account.Credentials.from_service_account_file')
@patch('utils.load.build')
def test_save_to_gsheets(mock_build, mock_creds, mock_exists):
    mock_exists.return_value = True
    df = pd.DataFrame([{'Title': 'T-shirt'}])
    
    mock_service = MagicMock()
    mock_build.return_value = mock_service
    
    save_to_gsheets(df, 'fake_creds.json', 'fake_id')
    
    mock_creds.assert_called_once()
    mock_build.assert_called_once()
    mock_service.spreadsheets().values().update().execute.assert_called_once()

@patch('utils.load.os.path.exists')
@patch('utils.load.service_account.Credentials.from_service_account_file')
def test_save_to_gsheets_no_creds(mock_creds, mock_exists):
    mock_exists.return_value = False
    df = pd.DataFrame([{'Title': 'T-shirt'}])
    save_to_gsheets(df, 'fake_creds.json', 'fake_id')
    mock_creds.assert_not_called()
