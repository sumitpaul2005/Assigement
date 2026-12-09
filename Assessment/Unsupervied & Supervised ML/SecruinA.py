"""
Q-1.
Explain why the mean is a misleading measure of central tendency for this delivery
time dataset. Which alternative measure would you recommend, and how does the concept of
skewness justify your choice? Describe what the shape of the distribution looks like.

Answer:
The mean is misleading** because a few extreme delivery times (over 90 minutes) increase the average and do not represent the delivery time experienced by most customers.

Alternative Measure:** Median is recommended because it is not significantly affected by outliers and represents the typical delivery time more accurately.

Skewness: The data is positively skewed (right-skewed) because most deliveries take 25–30 minutes, while a few take much longer.

Shape: The distribution has most values concentrated on the left and a long tail extending towards the right.

Conclusion: Median is the best measure to represent typical delivery time.

Q-2.
Apply Bayes' theorem to calculate the probability that a flagged order is truly
fraudulent. Clearly identify the prior probability, likelihood, and how you arrive at the posterior.
Explain why the result might surprise a non-technical stakeholder.

Answer:
- Prior Probability (Fraud) = 5%
- True Positive Rate = 90%
- False Positive Rate = 8%
- Legitimate Orders = 95%

Using Bayes' Theorem:

Posterior Probability = (Likelihood * Prior Probability) / Total Probability

P(Fraud | Flagged) = (0.90 * 0.05) / [(0.90 ** 0.05) + (0.08 * 0.95)]
= 0.045 / (0.045 + 0.076)
= 0.045 / 0.121
= 0.3719 * 100
Posterior Probability = 37.19%

Conclusion:
The probability that a flagged order is genuinely fraudulent is 37.19%. This may surprise a non-technical stakeholder because, despite detecting 90% of fraudulent orders correctly, many flagged orders are legitimate due to the low fraud rate (5%).

Q-3.
Identify two distinct preprocessing problems in this dataset that are directly
responsible for the large gap between training and test accuracy. For each problem, name the
specific technique you would apply to fix it and explain the mechanism by which the unresolved
issue causes overfitting.

Answer:
1. Missing Values (Restaurant Rating):
- Problem: Some restaurant ratings contain missing values.
- Technique: Apply Median Imputation to fill missing numeric values.
- Explanation: Missing values can affect model learning and create unreliable patterns, leading to poor performance on unseen test data.
2. Categorical Data Encoding:
- Problem: Payment method and cuisine type contain text values that the model cannot directly process.
- Technique: Apply One-Hot Encoding to convert categorical values into numeric columns.
- Explanation: Improper encoding can create false relationships between categories, causing the model to learn misleading patterns and perform poorly on test data.
Conclusion: Median Imputation and One-Hot Encoding help improve data quality and model generalization, reducing the risk of overfitting.

Q-4.
Explain why overall accuracy is a misleading primary metric for this problem. Which
model should the finance team adopt? Name the specific evaluation metric that best captures
the finance team's concern, define it mathematically, and justify your model choice using that
metric.

Answer:
1. Why Accuracy is Misleading:
Overall accuracy is misleading because the dataset is highly imbalanced, with only 1% fraudulent orders. A model can achieve high accuracy by predicting most orders as legitimate while missing many fraudulent orders.

2. Model Selection:
The finance team should adopt Model B because it correctly identifies 420 out of 500 fraudulent orders.

3. Evaluation Metric - Recall (Sensitivity):
Recall measures the proportion of actual fraudulent orders correctly identified by the model.

Formula:
Recall = TP / (TP + FN)
Calculation for Model B:
Recall = 420 / 500 * 100
Recall = 84%

4. Justification:
Model B has an 84% recall, meaning it detects 84% of fraudulent orders and misses only 16%.

Conclusion: Model B is the better choice because the finance team's main priority is minimising undetected fraud, and Recall directly measures this.

Q-5.
Compare K-Means and DBSCAN specifically for this use case. Recommend one
algorithm and justify your choice based on the stated data characteristics. Then describe one
meaningful limitation of your chosen algorithm that the marketing team should understand
before acting on the segments.

Answer:
1. Comparison between K-Means and DBSCAN:
- K-Means: Groups customers into a predefined number of clusters (K). It works well when clusters have similar density and are clearly separated.
- DBSCAN: Groups customers based on density. It can identify irregularly shaped clusters and detect outliers without specifying the number of clusters.

2. Recommended Algorithm: K-Means
K-Means is recommended because:

- Customers naturally form 3-4 distinct groups.
- Clusters have similar density.
- There are very few outliers.
- It is efficient for a large dataset of 80,000 customers.

3. Limitation of K-Means:
K-Means is sensitive to outliers and initial centroid selection. It also requires specifying the number of clusters (K) in advance.

Conclusion: K-Means is the better choice because the dataset has 3-4 clearly defined groups with similar density, making it suitable for customer segmentation and marketing strategies.

Q-6.
Explain the purpose of applying PCA before K-Means in this scenario. Describe how
PCA reduces dimensionality while retaining the most important variance in the data. What
trade-off must you consciously make when deciding how many principal components to retain,
and how would you use the explained variance ratio to guide that decision?

Answer:
1. Purpose of PCA:
PCA (Principal Component Analysis) is used before K-Means to reduce 35 features into fewer important features. It reduces training time, removes redundancy caused by correlated features, and makes clusters easier to visualise.

2. How PCA Works:
PCA transforms the original correlated features into new uncorrelated features called Principal Components (PCs). It keeps the components that capture the maximum variance (important information) in the data.

3. Trade-off:
- More components retain more information but increase complexity.
- Fewer components reduce complexity but may lose important information.

4. Explained Variance Ratio:
The explained variance ratio tells us how much information each principal component retains. We can use cumulative explained variance and generally select enough components to retain around 90-95% of the total variance.

Conclusion: PCA helps improve K-Means efficiency, reduces dimensionality, handles correlated features, and makes customer clusters easier to visualise and interpret.
"""