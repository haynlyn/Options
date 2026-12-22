import pandas as pd
from pathlib import Path, PosixPath
import os

PROJECT_ROOT=Path(__file__).parent.absolute()
DATA_DIR=PROJECT_ROOT/'data'

def get_stocks(ticker='', dt_start='19000101', dt_end='29991231'):
    if not ticker in os.listdir('data'):
        raise ValueError("Please provide an appropriate ticker symbol.")

    ticker_stock_dir = DATA_DIR/ticker/'stock'

    files = [ticker_stock_dir/f for f in os.listdir(ticker_stock_dir) if f >= dt_start and f <= dt_end]

    return files

def make_df_from_stock_file(file_or_files=None):
    if not isinstance(file_or_files, (str, list, Path)):
        raise TypeError("Please pass filename as string or a list of filenames.")

    if isinstance(file_or_files, (str, Path)):
        df = pd.read_json(file_or_files).T
        return df
    else:
        df = pd.concat([pd.read_json(file) for file in file_or_files], ignore_index=True)

