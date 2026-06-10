import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("titanic.csv")

print(df.head())
print(df.info())
print(df.describe())

plt.figure()
sns.countplot(x='Survived', data=df)
plt.title("Survival Count")

plt.figure()
sns.countplot(x='Sex', data=df)
plt.title("Male vs Female")

plt.figure()
sns.histplot(df['Age'].dropna(), bins=20)
plt.title("Age Distribution")

plt.figure()
sns.countplot(x='Pclass', data=df)
plt.title("Passenger Class Distribution")

plt.figure()
sns.boxplot(x='Pclass', y='Age', data=df)
plt.title("Age vs Passenger Class")

plt.show()