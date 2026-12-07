import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report,confusion_matrix

# Create or use a sample dataset of at least 120 records with features: order_value (float),
# delivery_distance_km (float), hour_of_day (int 0–23), and restaurant_rating (float), with a
# target column cancelled containing 1 (cancelled) and 0 (not cancelled) where approximately
# 20–25% are cancelled.

np.random.seed(42)

# Create sample dataset
n = 150

df = pd.DataFrame({
    "order_value": np.random.uniform(100, 1000, n).round(2),

    "delivery_distance_km": np.random.uniform(1, 15, n).round(2),

    "hour_of_day": np.random.randint(0, 24, n),

    "restaurant_rating": np.random.uniform(2.5, 5.0, n).round(1),

    "cancelled": [1] * 34 + [0] * 116
})

print(df)
print(df.isnull().sum())

# Split the data into 80% training and 20% test sets using train_test_split with stratify=cancelled
# and random_state=42.

X = df.drop("cancelled",axis=1)
y = df["cancelled"]

X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train a RandomForestClassifier with random_state=42, generate predictions on the test set,
# and print the full classification_report showing precision, recall, and F1-score for both classes.

model = RandomForestClassifier(n_estimators=100,
                               max_depth=5,
                               criterion="gini",random_state=42)

model.fit(X_train,y_train)

pre = model.predict(X_test)
print("Predicted : ",pre)

report = classification_report(y_test,pre)
print(report)

# Compute and print the confusion matrix as a labelled 2×2 table identifying TP, TN, FP, and FN
# values explicitly in the output.

cm = confusion_matrix(y_test,pre)

tp,tn,fp,fn = cm.ravel()

print("Confusion Matrix:")

print("\n             Predicted")
print("             0       1")
print("-------------------------")
print(f"Actual 0  | TN={tn}   FP={fp}")
print(f"Actual 1  | FN={fn}   TP={tp}")