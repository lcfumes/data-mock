import pandas as pd
from tabulate import tabulate

CSV_PATH = "data/mock_data.csv"

df = pd.read_csv(CSV_PATH)

total_registros = len(df)
media_idade = round(df["idade"].mean(), 2)
media_salario = round(df["salario"].mean(), 2)
maior_salario = round(df["salario"].max(), 2)
menor_salario = round(df["salario"].min(), 2)

status_counts = df["status"].value_counts().reset_index()
status_counts.columns = ["Status", "Quantidade"]

print("=" * 60)
print("ESTATISTICAS DO CSV")
print("=" * 60)

print(f"Total de registros : {total_registros}")
print(f"Media de idade     : {media_idade}")
print(f"Media salarial     : R$ {media_salario}")
print(f"Maior salario      : R$ {maior_salario}")
print(f"Menor salario      : R$ {menor_salario}")

print("\nSTATUS")
print(tabulate(status_counts, headers="keys", tablefmt="grid", showindex=False))

print("\nPREVIEW DOS DADOS")
print(tabulate(df.head(10), headers="keys", tablefmt="grid", showindex=False))
