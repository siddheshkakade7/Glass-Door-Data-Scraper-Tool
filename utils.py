# utils.py  
#Provides helper functions for data handling. Currently, it converts the list of scraped job dictionaries into a Pandas DataFrame and saves it neatly into a CSV file.

import pandas as pd

def save_to_csv(jobs, filename):
    df = pd.DataFrame(jobs)
    df.to_csv(filename, index=False)
