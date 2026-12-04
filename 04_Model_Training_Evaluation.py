from sklearn.linear_model import LogisticRegression
import pandas as pd
import joblib

from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix

X_train=joblib.load('X_train.pkl')
X_test=joblib.load('X_test.pkl')
Y_train=joblib.load('Y_train.pkl')
Y_test=joblib.load('Y_test.pkl')
model=LogisticRegression(random_state=42)

model.fit(X_train,Y_train)
print("model training complete")

y_pred=model.predict(X_test)
# print(len(y_pred))
# print(y_pred)

print("Accuracy",accuracy_score(Y_test,y_pred))
print("Precision",precision_score(Y_test,y_pred,pos_label='y'))
print("Recall",recall_score(Y_test,y_pred,pos_label='y'))
print("F1",f1_score(Y_test,y_pred,pos_label='y'))

print("confusion_matrxi",confusion_matrix(Y_test,y_pred))

joblib.dump(model,'loan_model.pkl')
joblib.dump(X_train.columns.tolist(),'model_columns.pkl')

print("Model and preprocessing files saved")