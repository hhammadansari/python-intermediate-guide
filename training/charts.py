import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('training\supermarket.csv')

category_sales = data.groupby('Gender')['gross income'].sum()

category_sales.plot(kind='bar', color='skyblue')
plt.title('Sales by Gender')
plt.xlabel('Gender')
plt.ylabel('Gross Income')
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()