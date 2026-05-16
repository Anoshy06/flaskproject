import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self):
        self.df = None
        self.numeric_columns = []

    def load_file(self, file_path):
        """Loads a CSV or Excel file into a pandas DataFrame."""
        try:
            if file_path.endswith('.csv'):
                self.df = pd.read_csv(file_path)
            elif file_path.endswith(('.xls', '.xlsx')):
                self.df = pd.read_excel(file_path)
            else:
                raise ValueError("Unsupported file format.")
            
            # Drop empty columns/rows if they are completely NA
            self.df.dropna(how='all', axis=1, inplace=True)
            self.df.dropna(how='all', axis=0, inplace=True)
            
            self._identify_numeric_columns()
            return True, "File loaded successfully."
        except Exception as e:
            self.df = None
            self.numeric_columns = []
            return False, str(e)

    def _identify_numeric_columns(self):
        """Identifies numeric columns in the loaded DataFrame."""
        if self.df is not None:
            self.numeric_columns = self.df.select_dtypes(include=[np.number]).columns.tolist()

    def get_column_stats(self, column_name):
        """Calculates descriptive statistics for a given column."""
        if self.df is None or column_name not in self.df.columns:
            return None
        
        # Drop NAs for statistics
        col_data = self.df[column_name].dropna()
        if col_data.empty:
            return None
        
        stats = {
            'Count': len(col_data),
            'Mean': col_data.mean(),
            'Median': col_data.median(),
            'Mode': col_data.mode().iloc[0] if not col_data.mode().empty else np.nan,
            'Min': col_data.min(),
            'Max': col_data.max(),
            'Range': col_data.max() - col_data.min(),
            'Variance': col_data.var(),
            'Std Dev': col_data.std()
        }
        return stats

    def get_dataframe_preview(self, num_rows=100):
        """Returns a preview of the dataframe."""
        if self.df is not None:
            return self.df.head(num_rows)
        return None
