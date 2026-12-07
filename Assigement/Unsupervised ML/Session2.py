import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Q1. <p>Build K-Means from scratch with NumPy in the same notebook: take 4 random rows of X_scaled (seed 42) as starting centroids, assign each student to the nearest centroid, move each centroid to the mean of its students, and stop when centroids stop moving (`np.allclose`) or after 100 rounds. Pass the distance as a function argument and run it with 'euclidean' and 'manhattan' from the same starting centroids, then print the rounds taken and the number of students whose cluster differs. Hint: If a cluster becomes empty, keep its old centroid.</p>
"""
df = pd.read_csv("Mall_Customers (1).csv")

X = df[["Annual Income (k$)","Spending Score (1-100)"]]

scaled = StandardScaler()
X = scaled.fit_transform(X)

np.random.seed(42)
random_idx = np.random.choice(len(X),4,replace=False)
print(random_idx)

centroids = X[random_idx].copy()
print(centroids)

def kmeans_scratch(X, centroids, distance="euclidean", max_iter=100):

    centroids = centroids.copy()

    for i in range(max_iter):

        # Calculate distance
        if distance == "euclidean":
            distances = np.sqrt(
                ((X[:, np.newaxis] - centroids) ** 2).sum(axis=2)
            )

        elif distance == "manhattan":
            distances = np.abs(
                X[:, np.newaxis] - centroids
            ).sum(axis=2)

        else:
            raise ValueError("Invalid distance")

        # Assign nearest cluster
        labels = np.argmin(distances, axis=1)

        # Calculate new centroids
        new_centroids = centroids.copy()

        for j in range(len(centroids)):

            points = X[labels == j]

            if len(points) > 0:
                new_centroids[j] = points.mean(axis=0)

        # Check whether centroids have stopped changing
        if np.allclose(centroids, new_centroids):
            return labels, new_centroids, i + 1

        centroids = new_centroids

    return labels, centroids, max_iter

e_labels, e_centroids, e_rounds = kmeans_scratch(
    X,
    centroids,
    distance="euclidean"
)
m_labels, m_centroids, m_rounds = kmeans_scratch(
    X,
    centroids,
    distance="manhattan"
)

different = np.sum(e_labels != m_labels)

print("Euclidean Rounds:", e_rounds)
print("Manhattan Rounds:", m_rounds)

print("Students with different clusters:", different)

df["euclidean_cluster"] = e_labels
df["manhattan_cluster"] = m_labels

print(df.head())
"""

# Q2. <p>Compare the two initialisation methods of scikit-learn `KMeans` on X_scaled with k=4: run `init='random'` and `init='k-means++'`, each with `n_init=1`, for `random_state` 0 to 9. Record inertia_ and n_iter_ for all 20 runs, save the mean, minimum and maximum of both measures for each method as 'init_comparison.csv', and print which method has the lower mean inertia.</p>
"""
df = pd.read_csv("Mall_Customers (1).csv")

X = df[["Annual Income (k$)","Spending Score (1-100)"]]

scaled = StandardScaler()
X = scaled.fit_transform(X)

result = []

for method in ["random", "k-means++"]:
    for seed in range(10):
        model = KMeans(
            n_clusters=4,
            init=method,
            random_state=seed,
            n_init=1   
        )
        
        model.fit(X)
        
        result.append({
            "method" : method,
            "random state" : seed,
            "inertia" : model.inertia_,
            "n_iter" : model.n_iter_
        })

df_result = pd.DataFrame(result)
print(df_result)

summary = df_result.groupby("method").agg({"inertia" : ["mean","max","min"],"n_iter" :  ["mean","max","min"]})
print(summary)

mean_inertia = df_result.groupby("method")["inertia"].mean()

print("Mean Inertia:")
print(mean_inertia)

best_method = mean_inertia.idxmin()

print("Lower Mean Inertia Method:", best_method)
"""

# Q3. <p>Choose k with the Elbow Method: fit `KMeans(n_clusters=k, init='k-means++', n_init=10, random_state=42)` for k from 1 to 10, save the inertia-against-k plot as 'coaching_elbow.png' and print your chosen k. Refit with it, add a cluster column to the students data, print the mean of every feature per cluster and save 'coaching_clusters.csv'. Run Restart & Run All, then push the notebook and output files to your GitHub repository 'unsupervised_ml_portfolio' in a folder named '02_kmeans'.</p>
"""
df = pd.read_csv("students_200.csv")
print(df)

X = df.drop("Student_ID",axis=1)

scaler = StandardScaler()
X = scaler.fit_transform(X)

wcss = []
for i in range(1,11):
    kmeans = KMeans(
        n_clusters=i,
        init="k-means++",
        n_init=10,
        random_state=42
    )
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)
    
plt.plot(range(1, 11), wcss, marker="o")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia (WCSS)")
plt.title("Elbow Method")
plt.show()


model = KMeans(
    n_clusters=3,
    init="k-means++",
    n_init=10,
    random_state=42
)
model.fit(X)

df["cluster"] = model.fit_predict(X)

cluster_mean = df.groupby("cluster").mean(numeric_only=True)
print("Cluster wise mean : \n",cluster_mean)

df.to_csv("coaching_clusters.csv", index=False)

print("coaching_clusters.csv saved successfully")
"""
# Q4. <p>Generate 240 students for a fictional coaching class in a notebook named 'coaching_kmeans.ipynb': student_id, avg_marks (30 to 98), attendance_pct (40 to 100) and weekly_study_hours (0 to 25), built from four hidden student types of 60 each with clearly different averages (`np.random.seed(42)`, `np.clip` to the ranges). Save 'coaching_students.csv', plot marks against attendance as 'coaching_scatter.png', and standardise the three features with `StandardScaler` into X_scaled of shape (240, 3).</p>

np.random.seed(42)

# Top Performance

marks1 = np.random.normal(88,5,60)
attendence1 = np.random.normal(92,4,60)
hours1 = np.random.normal(22,2,60)

# Avg Performance 

marks2 = np.random.normal(70,6,60)
attendence2 = np.random.normal(78,5,60)
hours2 = np.random.normal(14,3,60)

# Low Performance 

marks3 = np.random.normal(45,7,60)
attendence3 = np.random.normal(55,7,60)
hours3 = np.random.normal(5,2,60)

# Irregular students (60 students)
marks4 = np.random.normal(65, 6, 60)
attendance4 = np.random.normal(48, 5, 60)
hours4 = np.random.normal(8, 2, 60)

# Combine all students
avg_marks = np.concatenate([marks1, marks2, marks3, marks4])
attendance_pct = np.concatenate([attendence1, attendence2, attendence3, attendance4])
weekly_study_hours = np.concatenate([hours1, hours2, hours3, hours4])

# Apply limits
avg_marks = np.clip(avg_marks, 30, 98)
attendance_pct = np.clip(attendance_pct, 40, 100)
weekly_study_hours = np.clip(weekly_study_hours, 0, 25)

# Shuffle students
idx = np.random.permutation(240)

df = pd.DataFrame({
    "student_id": [f"S{i:03d}" for i in range(1, 241)],
    "avg_marks": avg_marks[idx],
    "attendance_pct": attendance_pct[idx],
    "weekly_study_hours": weekly_study_hours[idx]
})

print(df.head())
print(df.shape)

df.to_csv("coaching_students.csv", index=False)

print("CSV saved successfully!")

plt.figure(figsize=(8, 5))

plt.scatter(
    df["avg_marks"],
    df["attendance_pct"]
)

plt.xlabel("Average Marks")
plt.ylabel("Attendance Percentage")
plt.title("Students Marks vs Attendance")

plt.savefig("coaching_scatter.png", dpi=300)
plt.show()

X = df[["avg_marks" , "attendance_pct" , "weekly_study_hours"]]

scaler = StandardScaler()
X_scaler = scaler.fit_transform(X)

print(X_scaler.shape)