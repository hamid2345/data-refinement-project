import pandas as pd
import numpy as np

df = pd.read_csv('dirty_cafe_sales.csv')

cols_str = ['Item', 'Payment Method', 'Location', 'Transaction Date']
for col in cols_str:
    df[col] = df[col].replace(['ERROR', 'UNKNOWN', ''], np.nan)

num_cols = ['Quantity', 'Price Per Unit', 'Total Spent']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')

len_before = len(df)
df = df.drop_duplicates()
print(f'Doublons supprimés : {len_before - len(df)}')

df['Total_Calculated'] = df['Quantity'] * df['Price Per Unit']
mask = abs(df['Total Spent'] - df['Total_Calculated']) > 0.01
df.loc[mask, 'Total Spent'] = df.loc[mask, 'Total_Calculated']
df.drop('Total_Calculated', axis=1, inplace=True)

df = df.dropna(thresh=4)
print(f'Nouvelles dimensions : {df.shape}')

df['Item'] = df['Item'].str.lower().str.strip().fillna('unknown')
df['Payment Method'] = df['Payment Method'].str.lower().str.strip().fillna('unknown')
df['Location'] = df['Location'].str.lower().str.strip().fillna('unknown')

print(df.isnull().sum())
df.to_csv('cafe_sales_cleaned.csv', index=False)
print('Fichier nettoyé sauvegardé : cafe_sales_cleaned.csv')