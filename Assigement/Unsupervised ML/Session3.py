import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN,KMeans
from sklearn.preprocessing import StandardScaler
from  sklearn.neighbors import NearestNeighbors

# Q1. <p>Tune DBSCAN by sweeping `eps` over 0.2, 0.3, 0.4, 0.6 and 0.8 and `min_samples` over 5, 8 and 12. Save the number of clusters and noise points for all 15 combinations as 'dbscan_sweep.csv', print the combinations that give exactly 3 clusters, and store your pick in a dict named best_params. Hint: If none gives 3 clusters, add eps 1.0 to the grid.</p>
"""
df = pd.read_csv("Mall_Customers (1).csv")
print(df)

X = df.select_dtypes(include="number")

scaler = StandardScaler()
X = scaler.fit_transform(X)

eps = [0.2, 0.3, 0.4, 0.6, 0.8]
min_sample = [5,8,12]

result = []

for e in eps:
    for m in min_sample:
        model = DBSCAN(
            eps=e,
            min_samples=m
        )
        
        label = model.fit_predict(X)
        cluster = len(set(label)) - (1 if -1 in label else 0)
        noise = list(label).count(-1)
        result.append({
            "eps": e,
            "min_samples": m,
            "clusters": cluster,
            "noise_points": noise})
        
result_df = pd.DataFrame(result)
print(result_df)

three_cluster = result_df[result_df["clusters"] == 3]
print("Three Cluster : ",three_cluster)
"""
# Q2. <p>Compare K-Means with DBSCAN on the same points: fit `KMeans(n_clusters=3, n_init=10, random_state=42)` and `DBSCAN(**best_params)`, draw both results side by side as 'kmeans_vs_dbscan.png', and save a crosstab of true_group against each method's labels as 'method_comparison.csv'. Print the largest number of the 200 ring points that share one cluster label for each method. Run Restart & Run All, then push the notebook and output files to your GitHub repository 'unsupervised_ml_portfolio' in a folder named '03_dbscan'.</p>
"""
df = pd.read_csv("Wholesale customers data.csv")
print(df)

trur_group = df["Channel"]

X = df.drop(["Channel","Region"],axis=1)
scaler = StandardScaler()
X = scaler.fit_transform(X)

kmeans = KMeans(
    n_clusters=3,
    n_init=10,
    random_state=42
)
labelkm = kmeans.fit_predict(X)

# neg = NearestNeighbors(n_neighbors=5)
# n_fit = neg.fit(X)

# distance, indices = n_fit.kneighbors(X)
# distance = np.sort(distance,axis=0)

# plt.plot(distance)
# plt.show()

dbscan = DBSCAN(
    eps=2,
    min_samples=5
)
labeldb = dbscan.fit_predict(X)

cluster_pointdb = X[labeldb != -1]
noise_pointdb = X[labeldb == -1]

cluster_pointkm = X[labelkm != -1]
noise_pointkm = X[labelkm == -1]

plt.subplot(1,2,1)
plt.scatter(
    cluster_pointdb[:,0],
    cluster_pointdb[:,1],
    marker="o",
    cmap="viridis",
    label="Cluster"
)
plt.scatter(
    noise_pointdb[:,0],
    noise_pointdb[:,1],
    marker="X",
    label="Noise",
    color="red"
)
plt.title("DBSCAN")


plt.subplot(1,2,2)
plt.scatter(
    X[:,0],
    X[:,1],
    marker="o",
    label="Cluster",
    cmap="viridis"
)
plt.scatter(
    kmeans.cluster_centers_[:,0],
    kmeans.cluster_centers_[:,1],
    marker="o",
    label="Centroid",
    color="red"

)
plt.title("KMeans")
plt.savefig("kmeans_vs_dbscan.png")
plt.show()

result = pd.DataFrame({
    "true_group" : trur_group,
    "kmeans" : labelkm,
    "DBScan" : labeldb
})

print("Comparision Data")
print(result)

km_table = pd.crosstab(
    result["true_group"],
    result["kmeans"]
)
print("CrossTab..")
print(km_table)

db_table = pd.crosstab(
    result["true_group"],
    result["DBScan"]
)
print("CrossTab..")
print(db_table)

comparision = pd.concat(
    {
        "KMeans" :km_table,
        "DBSCAN" :db_table
    }
)
print(comparision)

km_cluster_max = X[labelkm != -1].max()
print(km_cluster_max)

db_cluster_max = X[labeldb != -1].max()
print(db_cluster_max)
"""

# Q3. <p>Generate 600 pickup points for a fictional auto-rickshaw service in a notebook named 'rickshaw_dbscan.ipynb' with `np.random.seed(42)`: pickup_id, x_km, y_km on a 10 by 10 km grid and a true_group column. Use 150 points in a blob at (2, 2) and 100 in a blob at (7, 6), both with spread 0.3, 200 points on a ring of radius 2.2 around (7, 6) with jitter 0.1, and 150 uniform noise points marked -1. Save 'pickups.csv' and a scatter 'pickups_raw.png'.</p>
"""
df = pd.read_csv("pickups.csv")
print(df.drop("true_group",axis=1))

X = df.drop(["pickup_id","true_group"],axis=1)

scaler = StandardScaler()
X = scaler.fit_transform(X)

# k = NearestNeighbors(
#     n_neighbors=3
# )
# kf = k.fit(X)
# dis,ind = kf.kneighbors(X)

# dis = np.sort(dis,axis=0)
# plt.plot(
#     dis[0:,2],
#     marker="o"
# )
# plt.show()

model = DBSCAN(
    eps=0.3,
    min_samples=5
)
label = model.fit_predict(X)

cluster_point = X[label != -1]
noise_point = X[label == -1]

plt.scatter(cluster_point[:,0],
            cluster_point[:,1],
            cmap="coolwarm",
            c=label[label != -1])
plt.scatter(noise_point[:,0],
            noise_point[:,1],
            marker="X",
            color="red")
plt.show()

df["DBSCAN"] = label
print(df)

cluster = df.groupby("DBSCAN").size()
print(cluster)
"""

# Q4. <p>Run `DBSCAN(eps=0.6, min_samples=8)` on x_km and y_km (both are in km, so no scaling is needed). Label every point as core, border or noise, print how many points of each type you get plus the number of clusters, and save a scatter chart with a different marker per type as 'dbscan_point_types.png'. Hint: Border points have a cluster label but are not in `core_sample_indices_`.</p>

df = pd.read_csv("pickups.csv")
print(df.drop("true_group",axis=1))

X = df.drop(["pickup_id","true_group"],axis=1)

scaler = StandardScaler()
X = scaler.fit_transform(X)

model = DBSCAN(
    eps=0.6,
    min_samples=5
)
label = model.fit_predict(X)

cluster_point = X[label != -1]
noise_point = X[label == -1]
boarder_point = model.core_sample_indices_

plt.scatter(cluster_point[:,0],
            cluster_point[:,1],
            cmap="coolwarm",
            c=label[label != -1])
plt.scatter(noise_point[:,0],
            noise_point[:,1],
            marker="X",
            color="red")
plt.scatter(boarder_point[:,0],
            boarder_point[:,1])
plt.show()

df["DBSCAN"] = label
print(df)

cluster = df.groupby("DBSCAN").size()
print(cluster)
