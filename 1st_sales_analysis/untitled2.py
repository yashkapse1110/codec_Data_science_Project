
import pandas as pd
df = pd.read_excel('c:\\Users\\DELL-2025\\Desktop\\internship\\Codec_projects\\1st_sales_analysis\\amazon_sales_dataset.xlsx')
df.head()        

df.describe()

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

df.isnull().sum()

df = df.dropna()

weekly_trend = df.groupby('Date')['Weekly_Sales'].sum()

weekly_trend.plot(title="Weekly Sales Trend", figsize=(15,5))

monthly_sales = df.groupby('Month')['Weekly_Sales'].mean()

monthly_sales.plot(kind='bar', title="Average Monthly Sales")

top_stores = df.groupby('Store')['Weekly_Sales'].sum().sort_values(ascending=False).head(10)
top_depts = df.groupby('Dept')['Weekly_Sales'].sum().sort_values(ascending=False).head(10)

top_stores

top_depts

df.groupby('IsHoliday')['Weekly_Sales'].mean()

df = df.copy()

import numpy as np
from sklearn.linear_model import LinearRegression

df.loc[:, 'TimeIndex'] = np.arange(len(df))

X = df[['TimeIndex']]
y = df['Weekly_Sales']

model = LinearRegression()
model.fit(X, y)

df.loc[:, 'Forecast'] = model.predict(X)

df.to_csv('amazon_sales_dataset_with_forecast.csv', index=False)