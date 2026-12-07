import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# Create a pandas DataFrame with at least 12 rows containing columns: order_id (int),
# restaurant_rating (float with at least 2 NaN values), payment_method (Cash / Card / Wallet),
# cuisine_type (Indian / Chinese / Italian / Fast Food), and order_value (float).

df = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105,
                 106, 107, 108, 109, 110,
                 111, 112, 113, 114, 115],

    "restaurant_rating": [4.5, 3.8, np.nan, 4.2, 3.5,
                          4.8, 4.0, np.nan, 3.9, 4.6,
                          3.7, 4.3, 4.1, 3.6, 4.9],

    "payment_method": ["Cash", "Card", "Wallet", "Cash", "Card",
                       "Wallet", "Cash", "Card", "Wallet", "Cash",
                       "Card", "Wallet", "Cash", "Card", "Wallet"],

    "cuisine_type": ["Indian", "Chinese", "Italian", "Fast Food", "Indian",
                     "Chinese", "Italian", "Fast Food", "Indian", "Chinese",
                     "Italian", "Fast Food", "Indian", "Chinese", "Italian"],

    "order_value": [250.50, 450.00, 320.75, 180.00, 550.50,
                    300.00, 420.25, 150.00, 275.50, 600.00,
                    350.75, 200.00, 480.50, 390.00, 700.00]
})
print(df)
print(df.isnull().sum())


# Fill missing restaurant_rating values with the column mean and verify no NaN values remain
# using isnull().sum().

df["restaurant_rating"] = df["restaurant_rating"].fillna(df["restaurant_rating"].mean())
print(df.isnull().sum())


# Apply one-hot encoding to both payment_method and cuisine_type using
# pd.get_dummies() and drop the original categorical columns from the DataFrame.

df = pd.get_dummies(
    df,
    columns=["payment_method", "cuisine_type"],
    dtype=int,
    drop_first=True
)
print(df)


# Apply MinMaxScaler from sklearn.preprocessing to the restaurant_rating and order_value
# columns only, then print the final preprocessed DataFrame.

scaler = MinMaxScaler()
df_scaler = scaler.fit_transform(df[["restaurant_rating" , "order_value"]])
print(df_scaler)