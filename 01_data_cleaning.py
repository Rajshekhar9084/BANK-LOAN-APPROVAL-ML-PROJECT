import pandas as pd 

df=pd.read_csv("messy_data.csv")
print(df)

print(df.head())
print(df.shape)
print(df.describe)
print(df.info())

print(df.isnull().sum())
df_cleaned=df.copy()
print(df_cleaned.isnull().sum())
print(df_cleaned.duplicated().sum())
print("before",df_cleaned.duplicated().sum())


df_clean=df_cleaned.drop_duplicates()
print(df_clean)

print("after",df_clean.duplicated().sum())

df_clean["Existing_Debt"]=df_clean["Existing_Debt"].fillna(df_clean["Existing_Debt"].mean)
df_clean["Annual_Income"]=df_clean["Annual_Income"].fillna(df["Annual_Income"].median)
df_clean["Credit_Score"]=df_clean["Credit_Score"].fillna(df_clean["Credit_Score"].mean)
df_clean["Loan_Amount"]=df_clean["Loan_Amount"].fillna(df_clean["Loan_Amount"].mean)
df_clean["Employment_Years"]=df_clean["Existing_Debt"].fillna(df_clean["Employment_Years"].median)
df_clean["Property_Area"]=df_clean["Property_Area"].fillna(df["Property_Area"].mode()[0])
df_clean["Gender"]=df_clean["Gender"].fillna(df["Gender"].mode()[0])
df_clean["Married"]=df_clean["Married"].fillna(df["Married"].mode()[0])
df_clean["Age"]=df_clean["Age"].fillna(df["Age"].median)
df_clean["Loan_Status"]=df_clean["Loan_Status"].fillna(df["Loan_Status"].mode()[0])


df_clean=df_clean.drop(columns=["Dependents","Employment_Type","Education"])
print(df_clean.isnull().sum())
print(df_clean.info())
cols=['Gender','Married','Loan_Status','Property_Area']
df_clean[cols]=df_clean[cols].apply(lambda x: x.str.strip().str.lower())
print(df_clean.describe())

colss=['Annual_Income','Credit_Score','Loan_Amount','Employment_Years','Existing_Debt',
       'Age']
print(df_clean[colss].dtypes)
df_clean[colss]=df_clean[colss].apply(pd.to_numeric,errors='coerce')
df_clean=df_clean.loc[df_clean[colss].apply(lambda x : x>=0).all(axis=1)]

print(df_clean["Loan_Status"])
print(df_clean.isnull().sum())

df_clean.to_excel("cleaned_data.xlsx",index=False)
