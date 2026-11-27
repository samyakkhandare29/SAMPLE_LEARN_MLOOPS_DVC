
import os
import pandas as pd

# Create sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)

# Add a new row for V2

new_row_loc = {'sushma': 'gf1', 'Age': 20, 'City': 'City1'}
df.loc[len(df.index)] = new_row_loc

# Add a new row for V3
# new_row_loc2 = {'Name': 'V3', 'Age': 30, 'City': 'City1'}
# df.loc[len(df.index)] = new_row_loc2

# Create data directory if it doesn't exist
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Define CSV file path
file_path = os.path.join(data_dir, 'sample_data.csv')

# Save DataFrame to CSV
df.to_csv(file_path, index=False)

print(f'CSV file saved to {file_path}')
