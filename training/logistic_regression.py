import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# 1. Load the data
df = pd.read_csv("C:/Users/hehnv/OneDrive/Desktop/dev/python/training/data.csv")

# 2. Define categorical and numeric columns
categorical_cols = ['OwnsCar', 'Gender', 'MaritalStatus']
numeric_cols = ['Age', 'Salary']

# 3. Separate features and target
X = df[categorical_cols + numeric_cols]
y = df['WillBuy']

# 4. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Apply OneHotEncoder on categorical columns
encoder = OneHotEncoder(drop='first', sparse_output=False)
X_train_cat = encoder.fit_transform(X_train[categorical_cols])
X_test_cat = encoder.transform(X_test[categorical_cols])

# 6. Get numeric values
X_train_num = X_train[numeric_cols].values
X_test_num = X_test[numeric_cols].values

# 7. Combine numeric and encoded categorical data
X_train_final = np.hstack([X_train_num, X_train_cat])
X_test_final = np.hstack([X_test_num, X_test_cat])

print(X_train_final)
print(X_test_final)

# 8. Train logistic regression
model = LogisticRegression()
model.fit(X_train_final, y_train)

# 9. Predict and evaluate
y_pred = model.predict(X_test_final)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
