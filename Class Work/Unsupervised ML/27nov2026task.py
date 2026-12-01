import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

df = pd.read_csv("Wholesale customers data.csv")
print(df)

X = df[["Channel" , "Region" , "Fresh" , "Milk" , "Grocery" , "Frozen" , "Detergents_Paper" , "Delicassen"]]

scaler = StandardScaler()
X = scaler.fit_transform(X)
"""
wcss = []
for i in range(1,11):
    kmeans = KMeans(
        n_clusters=i,
        init="k-means++",
        random_state=42,
        n_init=10
    )
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)
    
plt.plot(range(1,11),wcss,marker="o")
plt.show()
"""

model = KMeans(
    n_clusters=3,
    init="k-means++",
    random_state=42,
    n_init=10
)

df["cluster"] = model.fit_predict(X)

centroid = scaler.inverse_transform(model.cluster_centers_)

print("Centroid:\n", centroid)
print("WCSS:", model.inertia_)
"""
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=df["cluster"],
    cmap="coolwarm",
    s=100
)

plt.scatter(
    model.cluster_centers_[:, 0],
    model.cluster_centers_[:, 1],
    marker="X",
    color="red",
    s=200
)

plt.xlabel("Fresh (Scaled)")
plt.ylabel("Milk (Scaled)")
plt.title("Wholesale Customer Clustering")
plt.show()
"""
print(df.groupby("cluster")["cluster"].count())