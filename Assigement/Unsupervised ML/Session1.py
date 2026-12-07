import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split

# Q1. <p>Generate a dataset of 300 flats for a fictional housing society in a notebook named 'society_unsupervised_intro.ipynb', using `np.random.seed(42)`: flat_id (F001 to F300), 24 hourly columns hr_00 to hr_23 (average units used), avg_daily_units (their sum) and a hidden household_type (morning_peak, evening_peak or all_day) with clearly different hourly curves. Save 'society_labelled.csv', then save 'society_unlabelled.csv' without household_type and print both shapes. Hint: Use `df.drop(columns='household_type')`.</p>
"""
np.random.seed(42)

n = 300
flat_id = [f"F{i:03d}" for i in range(1, n+1)]

types = np.random.choice(
    ["morning_peak", "evening_peak", "all_day"],
    n
)

hours = np.arange(24)

morning = 0.25 + 2.8 * np.exp(-0.5*((hours-7)/1.8)**2)

evening = 0.25 + 3.0 * np.exp(-0.5*((hours-20)/2)**2)

all_day = 1.35 + 0.35 * np.exp(-0.5*((hours-9)/4)**2)

curves = {
    "morning_peak": morning,
    "evening_peak": evening,
    "all_day": all_day
}

data = []

for i in range(n):

    scale = np.random.uniform(0.8, 1.25)
    noise = np.random.normal(0, 0.12, 24)

    usage = np.maximum(
        0.05,
        curves[types[i]] * scale + noise
    )

    row = {
        "flat_id": flat_id[i]
    }

    for h in range(24):
        row[f"hr_{h:02d}"] = round(usage[h], 2)

    row["avg_daily_units"] = round(usage.sum(), 2)
    row["household_type"] = types[i]

    data.append(row)

df = pd.DataFrame(data)

df.to_csv("society_labelled.csv", index=False)

df_unlabelled = df.drop(columns="household_type")

df_unlabelled.to_csv("society_unlabelled.csv", index=False)

print("Labelled Shape:", df.shape)
print("Unlabelled Shape:", df_unlabelled.shape)

print(df.head())
print(df_unlabelled.head())
"""

# Q2. <p>Group the flats by hand using only 'society_unlabelled.csv'. Add morning_units (sum of hr_06 to hr_09) and evening_units (sum of hr_18 to hr_22), save one scatter chart of them as 'manual_groups.png', write threshold rules that fill a manual_group column, and print a `pd.crosstab` of manual_group against household_type from the labelled file. Constraint: Do not use any clustering or PCA yet.</p>
"""
df = pd.read_csv("society_unlabelled.csv")
print(df)

df["morning_units"] = df[["hr_06","hr_07","hr_08","hr_09"]].sum(axis=1)
df["evening_units"] = df[["hr_18","hr_19","hr_20","hr_20","hr_21","hr_22"]].sum(axis=1)

print(df)

df["manual_group"] = "all_day"

df.loc[
    df["morning_units"] > 1.20 * df["evening_units"],
    "manual_group"
] = "morning_peak"

df.loc[
    df["evening_units"] > 1.20 * df["morning_units"],
    "manual_group"
] = "evening_peak"

for i in df["manual_group"].unique():
    temp = df[df["manual_group"]==i]
    plt.scatter(
        temp["morning_units"],
        temp["evening_units"],
        label=i
        )
plt.xlabel("Morning Units")
plt.ylabel("Evening Units")
plt.title("Manual Grouping of Flats")
plt.legend()
plt.savefig("manual_groups.png")
plt.show()
"""
# Q3. <p>Find faulty meters without any labels. In a copy of the unlabelled data, multiply all hourly readings of 6 flats picked with `df.sample(6, random_state=42)` by 4 and recompute avg_daily_units. Flag flats whose z-score (mean and `.std()`) is above 3 or below -3, print how many of the 6 you caught and how many false alarms you got, and save the flagged rows as 'meter_anomalies.csv'.</p>
"""
df = pd.read_csv("society_unlabelled.csv")

cdf = df

sample = cdf.sample(6,random_state=42)

print(sample)

new_rating = sample.drop(["flat_id","avg_daily_units"],axis=1)
print(new_rating)

new_rating *= 4
print(new_rating)

new_rating["avg_daily_units"] = new_rating.mean(axis=1)
print(new_rating)

new_rating["z_score"] = ((new_rating["avg_daily_units"] - new_rating["avg_daily_units"].mean()) / new_rating["avg_daily_units"].std())
print(new_rating)

new_rating["anomaly"] = (
    (new_rating["z_score"] > 3) |
    (new_rating["z_score"] < -3)
)
false_alarms = len(
    set(new_rating[new_rating["anomaly"]].index) - set(new_rating.index)
)
print(new_rating)
"""

# Q4. <p>Build a similar-flat recommender from the 24 hourly columns of 'society_unlabelled.csv': create a 300 by 300 flat-to-flat correlation table, print the 3 flats most similar to F001 (not F001 itself), save them with their correlation as 'similar_flats.csv', and print whether all 3 share F001's household_type in the labelled file. Run Restart & Run All, then push the notebook and output files to your GitHub repository 'unsupervised_ml_portfolio' in a folder named '01_intro'. Hint: `df.set_index('flat_id')[hour_cols].T.corr()` correlates flats, not hours.</p>

df = pd.read_csv("society_unlabelled.csv")
print(df)

hour_cols = df.drop(["flat_id","avg_daily_units"],axis=1).columns
print(len(hour_cols))

cor = df.set_index('flat_id')[hour_cols].T.corr()
print(cor.shape)
print(cor.head())

similar = cor["F001"].drop("F001").sort_values(ascending=False)
top = similar.head(3)

print(top)

result = top.reset_index()

result.columns = ["flat_id", "correlation"]

print(result)

result.to_csv("similar_flats.csv", index=False)

labelled = pd.read_csv("society_labelled.csv")

print(labelled.head())
print(labelled.columns)

f001_type = labelled.loc[
    labelled["flat_id"] == "F001",
    "household_type"
].iloc[0]

top3_types = labelled[
    labelled["flat_id"].isin(top.index)
][["flat_id", "household_type"]]

print("F001 household type:", f001_type)

print("\nSimilar flats household types:")
print(top3_types)

all_same = (top3_types["household_type"] == f001_type).all()

print("\nDo all 3 flats share F001's household type?", all_same)