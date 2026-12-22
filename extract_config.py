from pathlib import Path
import json
import pytz
import os

# Define local directories to be used for storage.
# Abstract this away from the relevant download files.
CURRENT_DIR=Path(__file__).resolve().parent
PROJECT_ROOT=CURRENT_DIR
DOWNLOAD_DIR=PROJECT_ROOT / 'data'

# Establish timezone for ELT
EST_TIMEZONE = pytz.timezone('America/New_York')
