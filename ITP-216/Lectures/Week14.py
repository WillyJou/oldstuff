from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import numpy as np


'''
Machine Learning (ML): the study of algorithms that improve
themselves by experience
- Machine learning applies a prediction function to one or more
feature(s) of a dataset to get a desired label
Features (aka predictors, inputs, attributes, the X), think of a column in your spreadsheet
Labels (aka the prediction, response, output, the y)

Model: a hypothesis created from data by applying some machine
learning algorithm. Ideally, as more data is fed into the algorithm
the model improves

Training: involves giving the algorithm a set of inputs (features) and its expected outputs (labels)
After training, you will have a model (hypothesis) that will then map new unclassified data to one
of the categories/target labels/prediction trained on

ML Core Paradigms:
- supervised learning
- unsupervised learning
- reinforcement learning

Supervised learning: involves presenting the algorithm with example inputs (features) and their
desired/expected outputs (labels), given by a "teacher", and the goal is to learna general rule
that maps inputs to outputs. The training process continues until the model achieves the desired
level of accuracy on the training data. Desired accuracy depends on what the purpose is (ie
for self-driving cars, vs for food scanner)

Unsupervised learning: no labels are given to learning algorithm, leaving it on its own to find
structure in its input. It is used for clustering population in different groups. Unsupervised
learning can be useful for discovering hidden patterns in data

Semi-supervised learning: a mix of supervised and unsupervised.

Reinforcement learning: involves itself with how software agents should take actions in their
environment. Usually, this is done by trying the output to a reward function, and the algorithm
attempts to maximize this functions

Neural Networks
Naive Bayes
Logistic/Linear Regression
Decision Trees
Support Vector Machines (SVM)
K-Nearest Neighbor (knn)

scikit-learn (sklearn):
- implements a range of machine learning, preprocessing, cross validation, and visualization algorithms
using a unified interface
- Open source, commercially usable - BSD license
- Built on top of NumPy
- Simple and efficient tools for data mining and dat analysis. Including various classifications,
regressions, and clustering algorithms

The 5 step process of using scikit-learn for ML:
1. Wrangle -- formatting, NaN, nulls, etc
2. Split -- training portion and test portion
3. Train
4. Test
5. Validate

'''

iris = load_iris()

print(iris)
# print(type(iris))
# print(iris.keys())
# print(iris['target_names'])
# print(iris['DESCR'])
X_train, X_test, y_train, y_test = (train_test_split(iris['data'],
                                                     iris['target'],
                                                     test_size=0.25,
                                                     random_state=0))

knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_train, y_train)

# X_new = np.array([[4.2, 2.6, 1.4, 0.3]])
# prediction = knn.predict(X_new)
# prediction = int(prediction[0])
# print("prediction index, flower type: " , prediction, iris['target_names'][prediction])

y_pred = knn.predict(X_test)
print(y_pred[::-1]) # starting at the end, and counting backwards
pred_target_names = [str(iris['target_names'][y_pred[i]]) for i in y_pred]

print(f'{pred_target_names[::-1]=}')
actual_target_names = [str(iris['target_names'][y_test[i]]) for i in y_test]
print(f'{actual_target_names[::-1]=}')

print('mean accuracy:', knn.score(X_test, y_test))






