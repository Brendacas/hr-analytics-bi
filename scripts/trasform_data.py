import pandas as pd

#caminhos
RAW_PATH = "../data/raw/HR-Analytics.csv"
PROCESSED_PATH = "../data/processed/hr_analytics_processed.csv"

#leitura
df = pd.read_csv(RAW_PATH)

#transformar attrition em numero 
df["Attrition_num"] = df["Attrition"].map({"Yes": 1, "No": 0})

#criar faixa etaria
bins = [18, 25, 35, 45, 55, 65]
labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
df["AgeGroup"] = pd.cut(df["Age"], bins=bins, labels=labels)

turnover_rate = df["Attrition_num"].mean() * 100

print(f"Taxa de Turnover: {turnover_rate:.2f}%")

# salvar base tratada
df.to_csv(PROCESSED_PATH, index=False)