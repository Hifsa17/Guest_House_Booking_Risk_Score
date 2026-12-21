
import pandas as pd
import numpy as np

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

X = df.drop(columns=[
    "No-show or late cancellation",
    "Booking ID"
])
y = df["No-show or late cancellation"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Preprocessing
categorical_cols = X.select_dtypes(include=["object", "str"]).columns
numeric_cols = X.select_dtypes(include=["number"]).columns

preprocessor = ColumnTransformer([
    ("num", StandardScaler(), numeric_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
])

# Rule-based baseline
baseline_predictions = (
    (X_test["Lead time"] > 30) &
    (X_test["Deposit paid"] == "No")
).astype(int)

print("\nRule-Based Baseline Test Results")
print("Accuracy:", accuracy_score(y_test, baseline_predictions))
print("Precision:", precision_score(y_test, baseline_predictions, zero_division=0))
print("Recall:", recall_score(y_test, baseline_predictions, zero_division=0))

# Dummy reference model
dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)
dummy_predictions = dummy.predict(X_test)

print("\nDummy Reference Test Results")
print("Accuracy:", accuracy_score(y_test, dummy_predictions))
print("Precision:", precision_score(y_test, dummy_predictions, zero_division=0))
print("Recall:", recall_score(y_test, dummy_predictions, zero_division=0))

# Logistic Regression
log_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

log_model.fit(X_train, y_train)
log_predictions = log_model.predict(X_test)

print("\nLogistic Regression Test Results")
print("Accuracy:", accuracy_score(y_test, log_predictions))
print("Precision:", precision_score(y_test, log_predictions, zero_division=0))
print("Recall:", recall_score(y_test, log_predictions, zero_division=0))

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

print("\nRandom Forest Test Results")
print("Accuracy:", accuracy_score(y_test, rf_predictions))
print("Precision:", precision_score(y_test, rf_predictions, zero_division=0))
print("Recall:", recall_score(y_test, rf_predictions, zero_division=0))

# 5-Fold Cross-Validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Rule-based baseline CV
rule_accuracy = []
rule_precision = []
rule_recall = []

for _, test_idx in cv.split(X, y):
    X_fold = X.iloc[test_idx]
    y_fold = y.iloc[test_idx]

    predictions = (
        (X_fold["Lead time"] > 30) &
        (X_fold["Deposit paid"] == "No")
    ).astype(int)

    rule_accuracy.append(accuracy_score(y_fold, predictions))
    rule_precision.append(precision_score(y_fold, predictions, zero_division=0))
    rule_recall.append(recall_score(y_fold, predictions, zero_division=0))

print("\nRule-Based Baseline 5-Fold CV")
print("Accuracy:", np.mean(rule_accuracy))
print("Precision:", np.mean(rule_precision))
print("Recall:", np.mean(rule_recall))

# Logistic Regression CV
log_cv = cross_validate(
    log_model, X, y, cv=cv,
    scoring=["accuracy", "precision", "recall"]
)

print("\nLogistic Regression 5-Fold CV")
print("Accuracy:", log_cv["test_accuracy"].mean())
print("Precision:", log_cv["test_precision"].mean())
print("Recall:", log_cv["test_recall"].mean())

# Random Forest CV
rf_cv = cross_validate(
    rf_model, X, y, cv=cv,
    scoring=["accuracy", "precision", "recall"]
)

print("\nRandom Forest 5-Fold CV")
print("Accuracy:", rf_cv["test_accuracy"].mean())
print("Precision:", rf_cv["test_precision"].mean())
print("Recall:", rf_cv["test_recall"].mean())
