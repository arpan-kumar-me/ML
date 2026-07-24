# CHAPTER 02 : Supervised Learning

## Classification and Regression

### Classification

- Binary Classification 
 eg. Spam or Not

- MultiClass Classification
 eg. Iris

### Regression

 eg. Predict Salary based on Education

## Terms

- OverFitting : Too Complicated
- Underfitting : Too Simple

## KNN

### Merits

- Easy

### Demerits

- Slow for Large Data
- Degrades on Sparse Data

## Linear Models

### Linear Regressions (Ordinary Least Squares)

- Ridge Regression
 
 - More restricted model to avoid overfit
 - Penalty on L2
 - Simplicity > Performance on training dataset
 - With enough training data, regularization becomes less important, i.e, Linear = Ridge

- Lasso

 - To regularize linear regression
 - Penalty on L1
 - Tend to make many weights zero, i.e, considers fewer features
 - aplha >> = less features
 - alpha << = more features

 - Ridge > Lasso

- ElasticNet

 - Lasso + Ridge
 - Penalty on L1 and L2

### Linear Classification

- LogisticRegression

 - L2 Regularization
 - More C ==> Less Regularization ==> More Complex Model
 - Less C ==> More Regularization ==> Simpler Model ==> Most Coeff. 0 

- LinearSVC

 - L2 Regularization

#### NOTE

- Aplha in regression models
- C in LinearSVC and Logistic Regression

- Large Alpha or Small C ==> Simple Models

- Few features important ==> L1
- Default ==> L2

- Coefficients maybe hard to interpret

### Naive Bayes Classifiers

 - Faster but sligthly worse generalization
 - Data Point is compared to stats for each class and best match is predicted.

- GaussianNB
 - Any continuous data
 - Average value and Standard Deviation
 
- BernoulliNB
 - Binary Data
 - Text Data Classification
 - Feature Wise Sum

- MultinomialNB
 - Count Data
 - Text Data Classification
 - Average value
