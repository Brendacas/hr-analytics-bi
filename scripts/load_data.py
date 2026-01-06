import pandas as pd

# caminho do dataset
PATH = "../data/raw/HR-Analytics.csv"

df = pd.read_csv(PATH)

print("Linhas e colunas:", df.shape)
print(df.head())
print(df["Attrition"].value_counts())