import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report,confusion_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Create or load a dataset of at least 150 customers with three features: monthly_orders (int),
# avg_order_value (float), and avg_delivery_rating (float 1.0–5.0). Apply StandardScaler to all
# three features before clustering.

df = pd.read_csv("customer_order_clustering_dataset.csv")
print(df)

scaler = StandardScaler()
df = scaler.fit_transform(df)


# Run K-Means for k values from 2 to 9, record the inertia for each k, and plot the Elbow Method
# graph with k on the x-axis, inertia on the y-axis, and clear axis labels and a title.

wcss = []
for k in range(2,10):
    kmeans = KMeans(
        n_clusters=k,
        n_init=10,
        init="k-means++",
        random_state=42
    )
    kmeans.fit(df)
    wcss.append(kmeans.inertia_)
    
plt.plot(range(2,10),wcss,marker="o") 
plt.title("K-Means for k values from 2 to 9") 
plt.xlabel("Range(2-9)")
plt.ylabel("Inertia")
plt.show()


# Train a final K-Means model using the optimal k identified from the elbow graph and assign
# cluster labels to all customer records

X = df
model = kmeans = KMeans(
        n_clusters=3,
        n_init=10,
        init="k-means++",
        random_state=42
        )
df["cluster"] = model.fit_predict(X)
print(df)


# Apply PCA to reduce the scaled data to 2 components, then produce a scatter plot with each
# cluster in a distinct colour, a legend identifying cluster numbers, and axis labels showing PC1
# and PC2.

