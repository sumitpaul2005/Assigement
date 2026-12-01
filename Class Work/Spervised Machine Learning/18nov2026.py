import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.preprocessing import StandardScaler,LabelEncoder,MinMaxScaler,PolynomialFeatures
from sklearn.feature_selection import RFE
from sklearn.model_selection import train_test_split,GridSearchCV,cross_val_score,StratifiedKFold
from sklearn.linear_model import LinearRegression,LogisticRegression,Ridge,Lasso,ElasticNet
from sklearn.metrics import mean_absolute_error,r2_score,mean_squared_error,root_mean_squared_error,accuracy_score,confusion_matrix,classification_report,roc_curve,roc_auc_score,precision_recall_curve,log_loss
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB,MultinomialNB
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier,plot_tree,export_text
from sklearn.ensemble import RandomForestClassifier,GradientBoostingClassifier,AdaBoostClassifier
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline

# Read the CSV file into a DataFrame
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Display the first five rows and last five rows.
print(df.head())
print(df.tail())

# Check the number of rows and columns (dataset shape).
print(df.shape)

# Inspect column names and data types.
print(df.info())

# Generate descriptive statistics for numerical columns.
print(df.describe())

# Find missing values in every column.
print("Missing value")
print(df.isnull().sum())

# Check for duplicate records.
print("Duplicate : ",df.duplicated())

# Identify constant columns and columns that do not provide useful predictive information
constant_columns = [col for col in df.columns if df[col].nunique() == 1]
print("Constant Columns:", constant_columns)

df.drop(columns=constant_columns + ["EmployeeNumber"], inplace=True)

print("Remaining Columns:", df.shape[1])
print(df.head())


# Check unique values and value counts for categorical columns.
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    print("\nColumn:", col)
    print("Unique Values:", df[col].unique())
    print("Value Counts:\n", df[col].value_counts())


# Check the distribution of the target column: Attrition (Yes/No).
"""
sns.countplot(x=df["Attrition"])
plt.title("Distribution of Attrition")
plt.xlabel("Attrition")
plt.ylabel("Count")
plt.show()
"""

# Calculate the percentage of employees who left and stayed
l = (df["Attrition"] == "Yes").sum()
s = (df["Attrition"] == "No").sum()

total = len(df)

print("Left:", l / total * 100, "%")
print("Stay:", s / total * 100, "%")

# Analyze attrition by overtime status.
df["Attrition"] = df["Attrition"].map({"Yes" : 1, "No" : 0})
"""
overtime = df.groupby("OverTime")["Attrition"].sum()
plt.bar(overtime.index,overtime.values,color="red")
plt.title("OverTime vs Attrition")
plt.xlabel("Over Time")
plt.ylabel("Attrition")
plt.show()
"""

# Analyze attrition by department and job role.
"""
dept = df.groupby("Department")["Attrition"].sum()
job = df.groupby("JobRole")["Attrition"].sum()
fig,ax = plt.subplots(1,2,figsize = (10,5))
ax[0].bar(dept.index,dept.values)
ax[0].set_title("Department vs Attrition")
ax[0].set_xlabel("Department")
ax[0].set_ylabel("Attrition")

ax[1].bar(job.index,job.values,color="blue")
ax[1].set_title("Job Role vs Attrition")
ax[1].set_xlabel("Job Role")
ax[1].set_ylabel("Attrition")
ax[1].tick_params(axis = "x", rotation=90)
plt.show()
"""

# Compare monthly income for employees who left and stayed
month = df.groupby("Attrition")["MonthlyIncome"].sum()
print(month)

# Analyze attrition by job satisfaction and work-life balance.
"""
job = df.groupby("JobSatisfaction")["Attrition"].sum()
work = df.groupby("WorkLifeBalance")["Attrition"].sum()
fig, ax = plt.subplots(1, 2, figsize=(10, 5))

ax[0].bar(job.index, job.values, color="red")
ax[0].set_title("Job Satisfaction vs Attrition")
ax[0].set_ylabel("Attrition Rate")

ax[1].bar(work.index, work.values, color="blue")
ax[1].set_title("Work Life Balance vs Attrition")
ax[1].set_ylabel("Attrition Rate")

plt.tight_layout()
plt.show()
"""

# Explore relationships between numerical features using suitable plots or a correlation matrix.
"""
num = df.select_dtypes(include="number")
sns.heatmap(num.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
"""

# Remove duplicate records if any are found and confirmed to be duplicates
print("Duplicated records : ",df.duplicated().sum())

# Detect possible outliers using the IQR method.
"""
num = df.select_dtypes(include="number")
Q1 = num.quantile(0.25)
Q3 = num.quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outlier = ((num < lower) | (num > upper)).sum()
print("outlier : ",outlier)


sns.boxplot(data=num)
plt.xticks(rotation=90)
plt.title("Outlier Detection using IQR")
plt.show()
"""

# Separate independent variables (X) and target variable (y).
# df["EducationField"] = df["EducationField"].map({"Life Sciences" : 0,"Other" : 1,"Marketing" : 2,"Medical" : 3,"technical Degree" : 4})
# df["Gender"] = df["Gender"].map({"Male" :1,"Female":0})
# df["MaritalStatus"] = df["MaritalStatus"].map({"Single" : 0,"Married" : 1,"Divorced" : 2})
# df["OverTime"] = df["OverTime"].map({"No" : 0,"Yes" : 1})
# df["Department"] = df["Department"].map({"Human Resorces":0,"Research & Development" : 1,"Sales" : 2})

X = df.drop("Attrition",axis=1)
y = df["Attrition"]

# Split the dataset into training data (80%) and testing data (20%).
"""
X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
"""
# Identify numerical and categorical features.
num = df.select_dtypes(include="number").columns
cat = df.select_dtypes(include="object").columns
print("Numerical : ",num)
print("Categorical : ",cat)

# Apply suitable encoding to categorical features (for example, One-Hot Encoding).

cat_cols = X.select_dtypes(include="object").columns

X = pd.get_dummies(X, columns=cat_cols, dtype=int)

print(df.head())

# Scale numerical features for algorithms that are sensitive to feature scale, such as Logistic Regression
X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Keep preprocessing steps inside a pipeline to help prevent data leakage


# Check whether the Attrition target classes are imbalanced.
"""
print(df["Attrition"].value_counts())

sns.countplot(x="Attrition",data=df)
plt.title("Attrition Class Distribution")
plt.xlabel("Attrition")
plt.ylabel("Count")
plt.show()
"""

# Apply an appropriate imbalance-handling method such as SMOTENC because the dataset contains numerical and categorical features.


# Apply resampling only to training folds/data—not to the test set.


# Compare results with and without resampling if time permits.


# Train a Logistic Regression classification model.
logisticModel = LogisticRegression(max_iter=100,random_state=42)
logisticModel.fit(X_train,y_train)

RandomModel = RandomForestClassifier(n_estimators=100,criterion="gini",max_depth=3,random_state=42)
RandomModel.fit(X_train,y_train)

# Generate predictions on the untouched test dataset.
logisticPrediction = logisticModel.predict(X_test)
print("Logistic Prediction : ",logisticPrediction)

RandomPrediction = RandomModel.predict(X_test)
print("Random Forest Prediction : ",RandomPrediction)

# Compare accuracy, precision, recall, F1-score and ROC-AUC.
"""
l_acc = accuracy_score(y_test,logisticPrediction)
print("Logistic Accuracy : ",l_acc)
Classification_Report = classification_report(y_test,logisticPrediction)
print("Classification Report : ",Classification_Report)
lfpr,ltpr,lthresholds = roc_curve(y_test,logisticPrediction)
auc = roc_auc_score(y_test,logisticPrediction)
print("AUC : ",auc)

R_acc = accuracy_score(y_test,RandomPrediction)
print("Random Forest Accuracy : ",R_acc)
RClas = classification_report(y_test,RandomPrediction)
print("Random Forest Classification : ",RClas)
rfpr,rtpr,rthresholds = roc_curve(y_test,RandomPrediction)
Rauc = roc_curve(y_test,RandomPrediction)
print("Random AUC : ",Rauc)

fig,ax = plt.subplots(1,2,figsize = (15,5))
ax[0].plot(lfpr,ltpr,label=f"ROC = {auc:.2f}",color="red")
ax[0].set_title("ROC Logistic")
ax[0].set_xlabel('False Positive Rate')
ax[0].set_ylabel('True Positive Rate')

ax[1].plot(rfpr,rtpr,label=f"ROC = {auc:.2f}",color="blue")
ax[1].set_title("ROC Random Forest")
ax[1].set_xlabel('False Positive Rate')
ax[1].set_ylabel('True Positive Rate')
plt.show()
"""
# Review confusion matrices, paying particular attention to employees who actually left but were predicted to stay (falsenegatives).
lmatrix = confusion_matrix(y_test,logisticPrediction)
print("Confusion Matrix of Logistric : \n",lmatrix)
rmatrix = confusion_matrix(y_test,RandomPrediction)
print("Confusion matrix of Random forest : \n",rmatrix)

TN, FP, FN, TP = lmatrix.ravel()

print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print("True Positive:", TP)
print("\nEmployees who left but predicted to stay:", FN)

TN, FP, FN, TP = rmatrix.ravel()
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print("True Positive:", TP)
print("\nEmployees who left but predicted to stay:", FN)

# Extract feature importance from the Random Forest model.
importance = RandomModel.feature_importances_
fet = pd.DataFrame({
    "Feature" : X.columns,
    "Importance" : importance
})
fet = fet.sort_values(by="Importance",ascending=False)
print("Importance..")
print(fet)

# List and visualize the most important features.
"""
sns.barplot(data=fet,x="Feature",y="Importance")
plt.title("Top 10 Feature Importance - Random Forest")
plt.xlabel("Importance")
plt.ylabel("Features")
plt.show()
"""

# Explain that feature importance indicates predictive contribution, not causation.
"""
Feature importance in Random Forest indicates how much a feature contributes to the model's predictive performance.
- Higher importance means the feature is more useful for making predictions.
- Lower importance means the feature contributes less to the model.
- Feature importance does not prove that a feature causes employee attrition.
Example:
If OverTime has high feature importance, it means overtime helps the model predict employee attrition. It does not prove that overtime directly causes employees to leave.
"""

# Apply Stratified K-Fold Cross-Validation (for example, 5 folds) to assess model stability.
"""
kfold = StratifiedKFold(n_splits=5,random_state=42,shuffle=True)
score = cross_val_score(logisticModel,X,y,cv=kfold,scoring="accuracy")
print("Logistic Stratified KFold : ",score)

rscore = cross_val_score(RandomModel,X,y,cv=kfold,scoring="accuracy")
print("Logistic Stratified KFold : ",rscore)
"""
# Calculate and review the mean and standard deviation of the cross-validation scores.
cross = cross_val_score(logisticModel,X_train,y_train,cv=5)
print("Cross Validation : ",cross)
print("Mean Accuracy:", np.mean(cross))
print("Standard Deviation:", np.std(cross))

# Select a model for tuning based on validation results and the business objective
# LogisticRegression Model

# Define a hyperparameter grid for Random Forest (for example, number of trees, maximum depth and minimum samples).
grid ={
    "n_estimators" : [50,100,150],
    "max_depth" : [3,5,7],
    "min_samples_split" : [2,5,10],
    "min_samples_leaf" : [3,7,9]
}

print("Grid for Random Forest")
print(grid)

# Use GridSearchCV with Stratified K-Fold Cross-Validation and ROC-AUC scoring
kfold = StratifiedKFold(
    random_state=42,
    shuffle=True,
    n_splits=5
)
grid_search = GridSearchCV(
    RandomModel,
    param_grid=grid,
    scoring="roc_auc",
    cv=kfold,
    n_jobs=-1
)

grid_search.fit(X_train, y_train)
gpredicted = grid_search.predict(X_test)
print("Best Parameters:\n", grid_search.best_params_)
print("Best ROC-AUC Score:\n", grid_search.best_score_)
print("Best Model:\n", grid_search.best_estimator_)

# Record the best parameters and best cross-validation score
cross = cross_val_score(grid_search.best_estimator_,X_train,y_train,cv=5)
print("Cross Validation : ",cross)