import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.cluster import KMeans
from sklearn.datasets import make_moons

# 2. Load Dataset
# 3. Select Features
# 4. Visualize Original Data
# 5. Feature Scaling
# 6. Apply DBSCAN
# 7. Count Total Clusters
# 8. Count Customers in Each Cluster
# 9. Visualize DBSCAN Clusters
# 10. Identify Noise Points
# 11. Identify Core Points
# 12. Identify Border Points
# 13. Visualize Core, Border and Noise Points
# Noise Points
# read csv : 

df = pd.read_csv("Wholesale customers data.csv")

X = df.drop(["Channel","Region"],axis=1)

scaler = StandardScaler()
X = scaler.fit_transform(X)

"""
neighbour = NearestNeighbors(n_neighbors=5)
n_fit = neighbour.fit(X)

distance,indices = n_fit.kneighbors(X)
distance = np.sort(distance,axis=0)
plt.plot(distance)
plt.show()
"""

model = DBSCAN(eps=1.8,
               min_samples=5)
model.fit(X)

df["cluster"] = model.fit_predict(X)
print(df)

cluster_point = X[df["cluster"] != -1]
nois_point = X[df["cluster"] == -1] 

print(cluster_point)
print(nois_point)

plt.scatter(cluster_point[:,0],
            cluster_point[:,1],
            c=df["cluster"][df["cluster"]!=-1],
            marker="o",
            cmap="viridis")

plt.scatter(nois_point[:,0],
            nois_point[:,1],
            c="red",
            marker="X")
plt.show()

# Count Cluster
cluster = df.groupby("cluster").size()
print(cluster)

noise_count = df[df["cluster"] == -1].shape[0]
print(noise_count)



# pending  : 
"""
1. how  to decide the  EPS  value  using k distance  graph  . 
2. display  noise  point  ,  border point , core point  in  graph  .  
3. difference  shape using kmeans and  DBSCAN .

"""


