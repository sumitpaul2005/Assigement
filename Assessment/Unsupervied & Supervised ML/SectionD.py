
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.decomposition import PCA


# Load Dataset
df = pd.read_csv("food_delivery_cancellation_risk.csv")

print(df)
print("\nMissing Values:")
print(df.isnull().sum())


# Prepare Random Forest Model
X = df.drop("cancellation_status", axis=1)
y = df["cancellation_status"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

para = {
    "n_estimators": [100, 150, 200],
    "max_depth": [3, 5, 7]
}

model = RandomForestClassifier(random_state=42)

grid = GridSearchCV(
    model,
    param_grid=para,
    scoring="accuracy",
    cv=5
)

grid.fit(X_train, y_train)

pre = grid.predict(X_test)

print("\nRandom Forest Model Accuracy:",
      accuracy_score(y_test, pre) * 100, "%")


# Main Menu
while True:

    menu = """
            Press 1 : View Statistical Summary
            Press 2 : Predict Cancellation Risk for a New Order
            Press 3 : Run Order Segmentation
            Press 4 : Exit
            """

    print(menu)

    cho = input("Enter the choice: ")


    # Option 1: Statistical Summary
    if cho == "1":

        numeric_df = df.select_dtypes(include="number")

        print("\nMean:")
        print(numeric_df.mean())

        print("\nMedian:")
        print(numeric_df.median())

        print("\nMode:")
        print(numeric_df.mode())

        print("\nStandard Deviation:")
        print(numeric_df.std())

        print("\nSkewness:")
        print(numeric_df.skew())

        print("\nSkewness Interpretation:")

        for col in numeric_df.columns:

            value = numeric_df[col].skew()

            if value > 0.5:
                print(col, ": Positive Skewness (Right Skewed)")

            elif value < -0.5:
                print(col, ": Negative Skewness (Left Skewed)")

            else:
                print(col, ": Approximately Symmetrical")


    # Option 2: Cancellation Risk Prediction
    elif cho == "2":

        try:

            order_value = float(input("Enter order value: "))
            distance = float(input("Enter delivery distance: "))
            rating = float(input("Enter restaurant rating: "))

        except ValueError:

            print("Error: Please enter numeric values only!")
            continue


        if not np.isfinite(order_value) or not 0 < order_value <= 10000:
            print("Invalid order value! Enter between 0 and 10000.")
            continue

        if not np.isfinite(distance) or not 0 < distance <= 50:
            print("Invalid delivery distance! Enter between 0 and 50.")
            continue

        if not np.isfinite(rating) or not 1 <= rating <= 5:
            print("Invalid restaurant rating! Enter between 1 and 5.")
            continue


        new_data = pd.DataFrame([{
            "order_value": order_value,
            "delivery_distance_km": distance,
            "restaurant_rating": rating
        }])

        prediction = grid.predict(new_data)[0]

        probability = grid.predict_proba(new_data)[0][
            list(grid.classes_).index(1)
        ]

        if prediction == 1:
            print("\nHigh Cancellation Risk")

        else:
            print("\nLow Cancellation Risk")

        print("Cancellation Probability:",
              round(probability * 100, 2), "%")


    # Option 3: K-Means Order Segmentation
    elif cho == "3":

        # Select Numeric Features
        X = df.drop("cancellation_status", axis=1)

        # Standard Scaling
        sc = StandardScaler()
        X_scaled = sc.fit_transform(X)


        # Elbow Method
        wcss = []

        for k in range(1, 11):

            kmeans = KMeans(
                n_clusters=k,
                init="k-means++",
                n_init=10,
                random_state=42
            )

            kmeans.fit(X_scaled)

            wcss.append(kmeans.inertia_)


        # Elbow Graph
        plt.figure(figsize=(8, 5))

        plt.plot(
            range(1, 11),
            wcss,
            marker="o"
        )

        plt.title("Elbow Method")
        plt.xlabel("Number of Clusters (K)")
        plt.ylabel("WCSS / Inertia")
        plt.xticks(range(1, 11))
        plt.grid()
        plt.show()


        # Final K-Means Model
        k = 3

        kmeans = KMeans(
            n_clusters=k,
            init="k-means++",
            n_init=10,
            random_state=42
        )

        label = kmeans.fit_predict(X_scaled)

        df["cluster"] = label


        # Cluster Count
        cluster_count = df.groupby("cluster").size()

        print("\nTotal Orders in Each Cluster:")
        print(cluster_count)


        # Cluster Centroids
        centroid = sc.inverse_transform(
            kmeans.cluster_centers_
        )

        centroid_df = pd.DataFrame(
            centroid,
            columns=X.columns
        )

        print("\nCluster Centroids:")
        print(centroid_df.round(2))


        # PCA Visualization
        pca = PCA(n_components=2)

        X_pca = pca.fit_transform(X_scaled)


        plt.figure(figsize=(8, 5))

        for i in range(k):

            plt.scatter(
                X_pca[label == i, 0],
                X_pca[label == i, 1],
                label="Cluster " + str(i),
                alpha=0.7
            )

        plt.title("K-Means Clustering using PCA")
        plt.xlabel("Principal Component 1")
        plt.ylabel("Principal Component 2")
        plt.legend()
        plt.grid()
        plt.show()


    # Option 4: Exit
    elif cho == "4":

        print("Thank you!!")
        break


    else:

        print("Please enter a valid choice!")
