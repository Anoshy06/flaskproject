from services.data_processor import DataProcessor
import pandas as pd
import os

# Create dummy csv
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'Salary': [50000, 60000, 70000, 80000]
})
df.to_csv('test.csv', index=False)

# Test DataProcessor
dp = DataProcessor()
success, msg = dp.load_file('test.csv')
print(f"Load Success: {success}, Msg: {msg}")

if success:
    print(f"Numeric Columns: {dp.numeric_columns}")
    for col in dp.numeric_columns:
        print(f"Stats for {col}:")
        stats = dp.get_column_stats(col)
        print(stats)

os.remove('test.csv')
