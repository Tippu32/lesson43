import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

print(sns.get_dataset_names())

df=sns.load_dataset('penguins')

print(df.head(10))

print(df.shape)

print(df.isnull().sum())

print(df.describe())

print(df.dtypes)

df.hist(figsize=(12,8))
plt.show()

print(df.sex.value_counts())
print(df.species.value_counts())
print(df.island.value_counts())

sns.countplot(data=df,x="sex",palette="summer")
plt.show()

sns.countplot(data=df,x="island",palette="winter")
plt.show()

sns.countplot(data=df,x="species",palette="spring")
plt.show()
