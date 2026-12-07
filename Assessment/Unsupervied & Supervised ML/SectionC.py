
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans,DBSCAN
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,roc_auc_score,r2_score
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("food_delivery_cancellation_risk.csv")
print(df)
print(df.isnull().sum())

while True:
    menu = """
            Press 1 : View Statistical Summary
            Press 2 : Predict Cancellation Risk for a New Order
            Press 3 : Run Order Segmentation
            Press 4 : Exit
            """
    print(menu)
    cho = input("Enter the choice : ")
    
    if cho == "1":
        print("Mean : \n",df.select_dtypes(include="number").mean())
        print("Median : \n",df.select_dtypes(include="number").median())
        print("Mode : \n",df.select_dtypes(include="number").mode())
        print("Standard Deviation : \n",df.select_dtypes(include="number").std())
        print("Skewness : \n",df.select_dtypes(include="number").skew())

        print("\nSkewness Interpretation:")
        for col in df.select_dtypes(include="number").columns:
            value = df[col].skew()

            if value > 0.5:
                print(col, ": Positive Skewness")
            elif value < -0.5:
                print(col, ": Negative Skewness")
            else:
                print(col, ": Approximately Symmetrical")
        
    elif cho == "2":

        try:
            order_value = float(input("Enter order value: "))
            distance = float(input("Enter delivery distance: "))
            rating = float(input("Enter restaurant rating: "))
        except ValueError:
            print("Please enter numeric values only!")
            continue

        if not np.isfinite(order_value) or not 0 < order_value <= 10000:
            print("Invalid order value!")
            continue

        if not np.isfinite(distance) or not 0 < distance <= 50:
            print("Invalid delivery distance!")
            continue

        if not np.isfinite(rating) or not 1 <= rating <= 5:
            print("Invalid restaurant rating!")
            continue

        X = df.drop("cancellation_status",axis=1)
        y = df["cancellation_status"]
        
        X_train,X_test,y_train,y_test = train_test_split(
            X,y,test_size=0.2,random_state=42,stratify=y
        )
        
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        
        para = {
            "n_estimators" : [100,150,200],
            "max_depth" : [3,5,7]
        }
        
        model = RandomForestClassifier(random_state=42)
        
        grid = GridSearchCV(
            model,
            param_grid=para,
            scoring="accuracy",
            cv=5
        )

        grid.fit(X_train,y_train)

        new_data = pd.DataFrame([{
            "order_value": order_value,
            "delivery_distance_km": distance,
            "restaurant_rating": rating
        }])

        new_data = scaler.transform(new_data)

        prediction = grid.predict(new_data)[0]

        probability = grid.predict_proba(new_data)[0][
            list(grid.classes_).index(1)
        ]

        if prediction == 1:
            print("High Cancellation Risk")
        else:
            print("Low Cancellation Risk")

        print("Cancellation Probability:", round(probability * 100, 2), "%")
        
    elif cho == "3":

        X = df.drop("cancellation_status",axis=1)

        sc = StandardScaler()
        X = sc.fit_transform(X)

        kmeans = KMeans(
            n_clusters=3,
            random_state=42,
            n_init=10
        )

        label = kmeans.fit_predict(X)
        df["cluster"] = label

        print("\nDataset with Cluster Labels:")
        print(df)

        cluster = df.groupby("cluster").size()
        print("\nCluster Total:")
        print(cluster)

        centroid = sc.inverse_transform(kmeans.cluster_centers_)

        centroid_df = pd.DataFrame(
            centroid,
            columns=["order_value","delivery_distance_km","restaurant_rating"]
        )

        print("\nCluster Centroids:")
        print(centroid_df.round(2))

        plt.scatter(
            X[:,0],
            X[:,1],
            c=label,
            cmap="viridis"
        )

        plt.title("K-Means Order Segmentation")
        plt.xlabel("Order Value")
        plt.ylabel("Delivery Distance")
        plt.show()

    elif cho == "4":
        print("Thank you!!")
        break
    
    else:
        print("Please enter valid value!!")
