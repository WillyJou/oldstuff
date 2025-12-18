'''
Artificial Neural Networks (ANN)

nodes, connections (edges), layers

Perceptron: a supervised learning algorithm used for predicting a particular
class given inputs (as opposed to, for instance, predicting numeric value)

Multilayer Perceptron (MLP) a type of ANN algorithm in which node connections
do not form a cycle. This type of ANN is called a feedforward ANN

The Process of MLP
1. load the data
2. split the data
3. scale the training set
4. train the model
5. test the model

loss function: function that results in some numeric measure which represents
the sum of the errors made during training. The goal is to minimize the result
of the loss function

Backpropagation: calculates the gradient of the loss function. In many ML
algorithms (ANNs in particular), you feed some amount of information
back into the model to do things like re-adjust the weights of edges.

Optimization: fitting
- when creating a model, the goal is to fit the data as effectively as possible.
If not enough terms are considered, the resulting model will be underfit. If too many
terms are considered then the model will likely be overfit


The Confusion Matrix:
- a useful way to visualize as well as mathematically, assess the performance of a
particular classification model (True Negative, False Positive, False Negative, True Positive)
- The true positive rate is called sensitivity
- The true negative rate is called specificity
- sklearn can make a confusion matrix

Classification Report
- TP = True Positives, FP = False Positives, FN = False Negatives, FP = False Positives
- precision: positive predictive value = TP/(TP+FP)
- Recall: true positive rate = TP/(TP+FN)
- F1-score: weighted average of precision and recall = 2 / (recall + precision)
- Support: number of test-set occurrences of each class which are True
- Accuracy: proportion of correct among total = (TP + TN) / (TP + TN + FP + FN)
- Macro avg: average of the unweighted mean per label
- Micro avg: average of teh support-weighted mean per label

The Receiver Operating Characteristic (ROC) Curve:
- A graph which illustrates the classification abilities of a binary classifier. The dashed line
y=x represents a model which guesses randomly. As the FPR (1-specificity, x axi) is varied, the
TPR will improve or worsen. Ideally, the model will create a curve above to the left of the
random guess model.
'''
import numpy as np
from sklearn.datasets import load_iris, load_breast_cancer
from sklearn.metrics import confusion_matrix, classification_report, auc, roc_curve
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import matplotlib.pyplot as plt

#LOAD
iris = load_iris()

#SPLIT
X_train, X_test, y_train, y_test = (train_test_split(iris['data'],
                                                     iris['target'],
                                                     test_size=0.25,
                                                     random_state=0))

#SCALE

scaler = StandardScaler()
scaler.fit(X_train)
X_train = scaler.transform(X_train) # returns a modified copy
X_test = scaler.transform(X_test) #applying same transformation to test data

#TRAIN

mlp = MLPClassifier(hidden_layer_sizes=(10, 10, 10), max_iter=1000)

mlp.fit(X_train, y_train)

# TEST
predictions = mlp.predict(X_test)
# print(predictions)

accuracy = mlp.score(X_test, y_test)
# print('mean_accuracy:', accuracy)

cm = confusion_matrix(y_test, predictions)
# print('confusion matrix:\n' , cm)

#showing confusion matrix on matplotlib
fig, ax = plt.subplots(1, 1)
m = ax.matshow(cm)
fig.colorbar(m)
ax.xaxis.set_label_position('top')
labels = list(iris['target_names'])
ax.set(title='Confusion Matrix',
       xlabel='OUTPUT', ylabel='INPUT',
       xticks=np.arange(len(labels)),
       yticks=np.arange(len(labels)),
       xticklabels=labels, yticklabels=labels
)

plt.tight_layout()
# plt.show()

#classification report
class_rep = classification_report(y_test,
predictions)
# print('classification report:\n', class_rep)

# ...
# LOAD
data = load_breast_cancer()
print(data.DESCR)
# SPLIT
X_train, X_test, y_train, y_test = train_test_split(data.data,
data.target, test_size=0.25)
# TRAIN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
# TEST
predictions = knn.predict(X_test)
print('predictions:', predictions)

# ROC curve
probs = knn.predict_proba(X_test)
# np array slice syntax: grab all rows, 2nd column
preds = probs[:, 1]
fpr, tpr, threshold = roc_curve(y_test, preds)
roc_auc = auc(fpr, tpr)
fig, ax = plt.subplots(1, 1)
ax.plot(fpr, tpr, 'b', label='AUC = %0.2f' % roc_auc)
ax.plot([0, 1], [0, 1], 'r--') # random guess line
ax.set(ylabel='True Positive Rate (TPR)', xlabel='False Positive Rate (FPR)',
title='Receiver Operating Characteristic (ROC) curve', xlim=[0, 1.1], ylim=[0, 1])
ax.legend()
plt.show()
