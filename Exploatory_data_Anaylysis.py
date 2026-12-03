import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_excel("cleaned_data.xlsx")
df=df.loc[df['Annual_Income'] !=9999999]
# print(df.shape)
# print(df.info())
# print(df.describe())

# print(df['Loan_Status'].value_counts())
# df['Loan_Status'].value_counts().plot(kind='bar')

# plt.title('Loan_Approved_Distribution')

# plt.xlabel('Loan_Status')
# plt.ylabel('Number of Applicant')
# plt.show()

# df['Annual_Income'].plot(kind='hist',bins=20)
# plt.title('Annual_Incomedistribution')
# plt.xlabel('Annual_Income')
# plt.ylabel('Frequency')
# plt.show()
# print(df['Annual_Income'].max())
# print(df['Annual_Income'].nlargest(10).to_list())

# df['Credit_Score'].plot(kind='hist',bins=20)
# plt.title('Credit_Score_Distribution')
# plt.xlabel('Credit_Score')
# plt.ylabel('Frequency')
# plt.show()

# print(df['Loan_Amount'].nlargest(10).to_list())


df=df.loc[df['Loan_Amount'] !=5000000]
# print(df['Loan_Amount'].max())

# df['Loan_Amount'].plot(kind='hist',bins=20)
# plt.title('Loan_Amount distribution')
# plt.xlabel('Loan_Amount')
# plt.ylabel('Frequency')
# plt.show()

# print(df['Age'].min())
df=df.loc[df['Age']!=150]
df=df.loc[df['Age']!=0]

# print(df['Age'].nsmallest(10).to_list())
# df['Age'].plot(kind='hist',bins=20)
# plt.title('age distribution')
# plt.xlabel('Age')
# plt.ylabel('Frequency')
# plt.show()

# df['Existing_Debt'].plot(kind='hist',bins=20)
# plt.title('Existing_debt distribution')
# plt.xlabel('Existing_Debt')
# plt.ylabel('Frequency')
# plt.show()

# df['Employment_Years'].plot(kind='hist',bins=20)
# plt.title('Employment_year distribution')
# plt.xlabel('Employment_year')
# plt.ylabel('Frequency')
# plt.show()

df.to_excel("cleanned_data.xlsx")