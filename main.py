import pandas as pd
import plotly.express as px
import os
from datetime import datetime

class DataAutomator:
    def __init__(self, input_folder='data', output_folder='reports'):
        self.input_folder = input_folder
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def clean_data(self, file_name):
        path = os.path.join(self.input_folder, file_name)
        df = pd.read_csv(path)
        
        # 1. Remove Exact Duplicates
        df.drop_duplicates(inplace=True)
        
        # 2. Fix Column Names (Lower case, no spaces)
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_', regex=True)
        
        # 3. Handle Missing Values
        # Numeric: Fill with median | Categorical: Fill with 'Missing'
        for col in df.columns:
            if df[col].dtype in ['float64', 'int64']:
                df[col] = df[col].fillna(df[col].median())
            else:
                df[col] = df[col].fillna('Missing')
        
        return df

    def generate_report(self, df):
        # Create a Summary Bar Chart using Plotly
        fig = px.bar(df, x='category', y='sales', 
                     title=f"Automated Sales Report - {datetime.now().strftime('%Y-%m-%d')}",
                     color='category', template='plotly_dark')
        
        report_name = f"report_{datetime.now().strftime('%H%M%S')}.html"
        save_path = os.path.join(self.output_folder, report_name)
        fig.write_html(save_path)
        return save_path

    def run(self):
        files = [f for f in os.listdir(self.input_folder) if f.endswith('.csv')]
        if not files:
            print("No CSV files found in /data folder.")
            return

        for file in files:
            print(f"Processing: {file}...")
            cleaned_df = self.clean_data(file)
            report_path = self.generate_report(cleaned_df)
            
            # Save cleaned CSV
            cleaned_df.to_csv(os.path.join(self.output_folder, f"cleaned_{file}"), index=False)
            print(f"Success! Report saved at: {report_path}")

if __name__ == "__main__":
    bot = DataAutomator()
    bot.run()