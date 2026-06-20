import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('training/supermarket.csv')
plt.figure(figsize=(12, 7))
 
sns.stripplot(
    data=df,
    x='Product line',
    y='Total',
    hue='Gender',
    jitter=True,
    palette='Set1',
    alpha=0.7,
)

plt.title('Quantity purchased by gender for each product line')
plt.xlabel('Product Line')
plt.ylabel('Total Quantity Purchased')
plt.xticks(rotation=45)
plt.legend(title='Gender')
plt.grid(True)
plt.tight_layout()
plt.show()