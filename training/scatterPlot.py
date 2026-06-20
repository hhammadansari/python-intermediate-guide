import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('training/supermarket.csv')

plt.figure(figsize=(10, 6))
plt.scatter(df['Unit price'], df['gross income'], alpha=0.7, c='green', edgecolors='w')
plt.title('Scatter Plot of Unit Price vs Gross Income')
plt.xlabel('Unit Price')
plt.ylabel('Gross Income')
plt.grid(True)
plt.show()