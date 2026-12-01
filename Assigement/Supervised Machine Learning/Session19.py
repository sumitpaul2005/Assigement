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

# Q1. Download a public dataset of online product reviews (for example, from Kaggle or UCI), split it into features and target, and use GridSearchCV to tune the 'max_depth' and 'n_estimators' hyperparameters of a RandomForestClassifier to predict if a review is positive or negative.

df = pd.read_csv("online product review.csv",sep="\t",
    names=["review", "sentiment"])
print(df.head(5))
print(df.isnull().sum())

X = df[[""]]