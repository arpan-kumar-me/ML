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

## Naive Bayes Classifiers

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

## Decision Trees

- To control overfitting
  - pre-pruning
        - Stopping tree early
          - max_depth
          - max_leaf_nodes
          - min_samples_leaf
  - post-pruning
        Removing small nodes later

- Feature Importance
  - 0 means not used at all
  - 1 means perfectly predicts the target

- Decision Tree Regressor cannot extrapolate, i.e, make predictions outside the training range 

### Ensembles

 Ensembles are methods that combine multiple ML Models to create powerful models.

- Random Forests
  - Collection of Decision Trees each being slightly different from otherNivo (Girls Only)
  - It is time-consuming
  - Do not perform well on very high dimension sparse data


- Gradient Boosted Regression 
  - Every tree corrects the mistake of previous tree
  - More learning rate --> stronger correction
  - max_depth, learning_rate
  - requires careful tuning
  - increasing n_estimators --> more complex --> overfitting
  - max_depth is kept low and generally less than 5


## Kerelized Support Vector Machines

- Polynomial Kernel
- Radial Basis Function Kernel

- SVM Learns how important each datatype is 
- The ones that lie on border between the classes and help define decision boundary are called support vectors.
- svm.support_vectors_

- gamma parameter : inverse of width of gaussian kernel
  - Determines how far the influence of a single training example reaches
  - High Value --> Limited Reach --> More Complex

- C parameter : Regularisation parameter
- Limits the importance of each point