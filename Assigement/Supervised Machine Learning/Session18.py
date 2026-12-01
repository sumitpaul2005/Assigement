import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler,LabelEncoder,MinMaxScaler,PolynomialFeatures
from sklearn.feature_selection import RFE
from sklearn.model_selection import train_test_split,GridSearchCV,cross_val_score,StratifiedKFold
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

# Q1. Load the Iris dataset using scikit-learn and use cross_val_score() with a KNeighborsClassifier to compute the average accuracy using 5-fold cross-validation.
"""
i = load_iris()

X = i.data
y = i.target

X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

model = KNeighborsClassifier(
    n_neighbors=2
)
model.fit(X_train,y_train)

pre = model.predict(X_test)
print("Predicted : ",pre)

acc = accuracy_score(y_test,pre)
print("Accuracy : ",acc)

cross = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="accuracy"
)

print("Cross Validation Score : ",cross)
"""

# Q2. For a dataset of your choice (e.g., Titanic or any from scikit-learn), perform 10-fold cross-validation using cross_val_score() with a DecisionTreeClassifier and print the accuracy for each fold.
"""
df = pd.read_csv("Titanic-Dataset_2.csv")
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Sex"] = df["Sex"].map({"male" : 1,"female" : 0})
print(df.isnull().sum())

X = df[["Sex","Age","SibSp","Parch"]]
y = df["Survived"]

X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = DecisionTreeClassifier(criterion="gini",max_depth=4,random_state=42)
model.fit(X_train,y_train)


cross = cross_val_score(model,X_train,y_train,cv=10,scoring="accuracy")
print("Cross Validation : ",cross)
"""

# Q3. Use StratifiedKFold from scikit-learn to split the Iris dataset and compare the distribution of target classes in each fold to show how stratified sampling works.<br><br><em><strong>Hint:</strong> Print the class counts for each fold to verify stratification.</em>
"""
i = load_iris()

X = i.data
y = i.target

X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

cross = StratifiedKFold(
    n_splits=5,
    random_state=42,
    shuffle=True
)

for fold, (train_index, test_index) in enumerate(cross.split(X, y)):
    print(f"\nFold {fold + 1}")

    y_train = y[train_index]
    y_test = y[test_index]

    print("Training class counts:", np.bincount(y_train))
    print("Testing class counts:", np.bincount(y_test))
    
"""
# Q4. Experiment with different values of 'cv' (3, 5, 10) in cross_val_score() for a RandomForestClassifier on the Wine dataset and report which value gives the most stable (least variable) accuracy scores.<br><br><em><strong>Hint:</strong> Look at the standard deviation of the scores for each cv value.</em>

w = load_wine()

X = w.data
y = w.target

X_train,X_test,y_train,y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    criterion="entropy",
    max_depth=5
)
model.fit(X_train,y_train)
grid = [3,5,10]
for i in grid:
    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=i,
        scoring="accuracy"
    )

    print("CV =", i)
    print("Accuracy Scores:", scores)
    print("Mean Accuracy:", np.mean(scores))
    print("Standard Deviation:", np.std(scores))
    
# Q5. Use ChatGPT or Copilot to help you write a function that takes any classifier and dataset, runs k-fold cross-validation using cross_val_score(), and returns the mean and standard deviation of the scores. Paste the code you generated and briefly describe how the AI tool improved your solution.

from sklearn.model_selection import cross_val_score
import numpy as np

def evaluate_model(model, X, y, cv=5):

    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="accuracy"
    )

    mean_score = np.mean(scores)
    std_score = np.std(scores)

    print("Cross Validation Scores:", scores)
    print("Mean Accuracy:", mean_score)
    print("Standard Deviation:", std_score)

    return mean_score, std_score

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier

w = load_wine()

X = w.data
y = w.target

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

mean, std = evaluate_model(model, X, y, cv=5)