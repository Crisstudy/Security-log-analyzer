
import csv
from pathlib import Path

arquivo_csv = Path(__file__).resolve().parent.parent / "data" / "auth_logs.csv"

with arquivo_csv.open("r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)

    for registro in leitor:
        print(registro)
