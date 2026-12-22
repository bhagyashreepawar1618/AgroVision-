import joblib
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, f1_score, recall_score, precision_score

#Load data
df = pd.read_csv('data/processed/cleaned_fertilizer_data.csv')

X = df.drop("Fertilizer Name", axis = 1)
y = df["Fertilizer Name"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.2, random_state = 42, stratify = y
)

num_features = X.select_dtypes(exclude = 'str').columns
cat_features = X.select_dtypes(include = 'str').columns

preprocessor = ColumnTransformer([
    ("OneHotEncoder", OneHotEncoder(), cat_features),
    ("StandardScaler", StandardScaler(), num_features)
])

X_train_transformed = preprocessor.fit_transform(X_train)
X_test_transformed = preprocessor.transform(X_test)
print(X_train_transformed.shape, X_test_transformed.shape)

model = RandomForestClassifier(random_state = 42, n_estimators = 300)
model.fit(X_train_transformed, y_train)

print("Test accuracy:", model.score(X_test_transformed, y_test))

# Save BOTH the model and the preprocessor
joblib.dump(model, "model/model.pkl")
joblib.dump(preprocessor, "model/preprocessor.pkl")
print("Model and preprocessor saved successfully.")
