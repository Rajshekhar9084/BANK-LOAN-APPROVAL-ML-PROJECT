import pandas as pd
import joblib

df=pd.read_excel("cleanned_data.xlsx")

X=df.drop(columns=['Unnamed: 0','Applicant_ID','Loan_Status'])
Y=df['Loan_Status']

# print(X.head())
# print(Y.head())

# print(X.dtypes)
# print("-----")
# print(Y.dtypes)

# print(df.columns)
from sklearn.preprocessing import LabelEncoder,OneHotEncoder

le=LabelEncoder()
Y_encoded=Y.copy()

Y_encoded['Loan_Status_encoded']=le.fit_transform(Y_encoded)
# print(Y_encoded['Loan_Status_encoded'])


cols=['Gender','Married','Property_Area']

X_encoded=pd.get_dummies(X,columns=cols,dtype='int64')
# print(X_encoded.head())
# print(X_encoded.dtypes)

Y_encoded=Y_encoded[:-1]



from sklearn.model_selection import train_test_split

X_train,X_test,Y_train,Y_test =train_test_split(
    X_encoded,
    Y_encoded,
    test_size=0.2,
    random_state=42
)
# print(X_train)
# print(Y_test)

num_cols=['Annual_Income','Credit_Score','Loan_Amount','Employment_Years','Existing_Debt']
from sklearn.preprocessing import StandardScaler

sc=StandardScaler()


X_train[num_cols]=sc.fit_transform(X_train[num_cols])

X_test[num_cols]=sc.transform(X_test[num_cols])

joblib.dump(X_train,'X_train.pkl')
joblib.dump(X_test,'X_test.pkl')
joblib.dump(Y_train,'Y_train.pkl')
joblib.dump(Y_test,'Y_test.pkl')
joblib.dump(sc,'scaler.pkl')

print(X_train)
