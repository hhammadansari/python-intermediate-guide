import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score, classification_report
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

df = pd.read_csv('C:/Users/hehnv/OneDrive/Desktop/dev/python/training/data.csv')

y = df['WillBuy']
X = df.drop('WillBuy', axis=1)


categorical_columns = ['OwnsCar', 'Gender', 'MaritalStatus']
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(drop='first'), categorical_columns)
    ],
    remainder='passthrough' # Keep numeric columns as-is
)

pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])

# X_transformed = preprocessor.fit_transform(X)

test = X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipeline.fit(X_train, y_train) # model training

# 7. Predict on test set
y_pred = pipeline.predict(X_test) # this line uses the trained model to make predictions on the test set.

# 8. Evaluate the model
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# print(X_test)
# print(X_train)
# print(y_test)
# print(y_train)

# Column tarnsformer : applies different preprocessing steps to different columns, in this case we apply one-hot encoding to categorical columns.

# dorps the first category of each categorical variable to avoid the dummy variable trap (multicollinearity).

# pipeline in sklean is a way to change multiple steps into single objects.