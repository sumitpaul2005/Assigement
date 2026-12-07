import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler,LabelEncoder,MinMaxScaler,PolynomialFeatures
from sklearn.feature_selection import RFE
from sklearn.model_selection import train_test_split,GridSearchCV,cross_val_score,StratifiedKFold,RandomizedSearchCV
from sklearn.linear_model import LinearRegression,LogisticRegression,Ridge,Lasso,ElasticNet
from sklearn.metrics import mean_absolute_error,r2_score,mean_squared_error,root_mean_squared_error,accuracy_score,confusion_matrix,classification_report,roc_curve,roc_auc_score,precision_recall_curve,log_loss
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB,MultinomialNB
from sklearn.datasets import load_iris,load_wine
from sklearn.tree import DecisionTreeClassifier,plot_tree,export_text
from sklearn.ensemble import RandomForestClassifier,GradientBoostingClassifier,AdaBoostClassifier
from sklearn.svm import SVC
from imblearn.over_sampling import SMOTE

# Q1. Download a public dataset of online product reviews (for example, from Kaggle or UCI), split it into features and target, and use GridSearchCV to tune the 'max_depth' and 'n_estimators' hyperparameters of a RandomForestClassifier to predict if a review is positive or negative.
"""
df = pd.read_csv("product_reviews_100.csv")
print(df.head(5))
print(df.isnull().sum())

vet = CountVectorizer()
X = vet.fit_transform(df["review"])
y = df["sentiment"]

X_train, X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

para = {
    "n_estimators" : [50,100,150],
    "max_depth" : [3,5,7]
}

model = RandomForestClassifier(
    criterion="entropy",
    random_state=42
)

grid = GridSearchCV(
    model,
    param_grid=para,
    cv=6,
    scoring="accuracy"
)

grid.fit(X_train,y_train)

pre = grid.predict(X_test)
print("Predicted : ",pre)

acc = accuracy_score(y_test,pre)
print("Accuracy : ",acc)
"""

# Q2. Use RandomizedSearchCV to tune the 'C' and 'gamma' parameters of an SVM classifier on a dataset of your choice (such as predicting if an Instagram post will get high engagement based on features like caption length, time of posting, and hashtag count).<br><br><em><strong>Hint:</strong> Limit the number of iterations in RandomizedSearchCV to 10 for faster results.</em>
"""
df = pd.read_csv("instagram_engagement_200_records.csv")
print(df.head())

X = df[["caption_length","posting_hour","hashtag_count"]]
y = df["engagement"]

X_train, X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

para = {
    "C" : [1,5,10],
    "gamma" : ["auto","scale"]
}

model = SVC(
    random_state=42
)

rgrid = RandomizedSearchCV(
    model,
    param_distributions=para,
    n_iter=10,
    scoring="accuracy",
    cv=5
)

rgrid.fit(X_train,y_train)

pre = rgrid.predict(X_test)
print("Predicted : ",pre)

print("ROC and AUC : ",rgrid.best_score_)
print("Best Parameter : ",rgrid.best_params_)
print("Best Model : ",rgrid.best_estimator_)

acc = accuracy_score(y_test,pre)
print("Accuracy : ",acc)
"""

# Q3. Pick a dataset with a clear class imbalance (for example, fraud detection or rare event prediction), and apply SMOTE to oversample the minority class before running hyperparameter tuning with GridSearchCV on a RandomForestClassifier.<br><br><em><strong>Hint:</strong> Use the imblearn library’s SMOTE class for oversampling.</em>

df = pd.read_csv("creditcard.csv")
print(df.head())

X = df.drop("Class",axis=1)
y = df["Class"]

X_train, X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

smote = SMOTE()

X_train,y_train = smote.fit_resample(X_train,y_train)

model = RandomForestClassifier(
    random_state=42
)

para = {
    "n_estimators" : [50,100,150],
    "max_depth" : [1,3,5]
}

grid = GridSearchCV(
    model,
    param_grid=para,
    cv=5,
    scoring="accuracy"
)
grid.fit(X_train,y_train)

print("Best Parameters:", grid.best_params_)
print("Best Score:", grid.best_score_)