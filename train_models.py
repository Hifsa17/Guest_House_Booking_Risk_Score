
import pandas as pd

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score

# Load dataset
df = pd.read_csv("guest_house_bookings.csv")

print("Dataset loaded:", len(df), "records")

# Features and target
X = df.drop(columns=[
    "No-show or late cancellation",
    "Booking ID"
])
y = df["No-show or late cancellation"]

# Identify columns
categorical_cols = X.select_dtypes(include=["object", "string"]).columns
numeric_cols = X.select_dtypes(include=["number"]).columns

# Preprocessing
preprocessor = ColumnTransformer([
    ("num", StandardScaler(), numeric_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Baseline model
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)

# Logistic Regression
log_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

log_model.fit(X_train, y_train)
log_predictions = log_model.predict(X_test)

# Random Forest
rf_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

rf_model.fit(X_train, y_train)
rf_predictions = rf_model.predict(X_test)

# Print results
models = {
    "Baseline": baseline_predictions,
    "Logistic Regression": log_predictions,
    "Random Forest": rf_predictions
}

for name, predictions in models.items():
    print("\n", name)
    print("Accuracy:", accuracy_score(y_test, predictions))
    print("Precision:", precision_score(y_test, predictions, zero_division=0))
    print("Recall:", recall_score(y_test, predictions, zero_division=0))

# 5-Fold Cross Validation for Logistic Regression
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

cv_results = cross_validate(
    log_model,
    X,
    y,
    cv=cv,
    scoring=["accuracy", "precision", "recall"]
)

print("\n5-Fold Cross-Validation (Logistic Regression)")
print("Average Accuracy:", cv_results["test_accuracy"].mean())
print("Average Precision:", cv_results["test_precision"].mean())
print("Average Recall:", cv_results["test_recall"].mean())
