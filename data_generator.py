import pandas as pd
import numpy as np

def create_sample_data():
    data = {
        'Date': ['2023-01-01', '2023-01-01', '2023-01-02', '2023-01-03', None],
        'Category': ['Tech', 'Tech', 'Furniture', 'Tech', 'Furniture'],
        'Sales': [500, 500, 150, None, 300],
        'Units': [5, 5, 2, 10, 3]
    }
    df = pd.DataFrame(data)
    df.to_csv('data/raw_sales_data.csv', index=False)
    print("Sample 'dirty' data created in /data folder.")

if __name__ == "__main__":
    import os
    os.makedirs('data', exist_ok=True)
    create_sample_data()