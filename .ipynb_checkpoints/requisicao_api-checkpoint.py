import pandas as pd
import requests
import os
import subprocess


class Coleta_dados:
    def __init__(self):
        self.requisicao()

    def requisicao(self):
        bc_dolar = "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial='06-01-2025',dataFinalCotacao='01-01-2026')"
        self.parametros = {
            "$format": "json",
            "$top": 10001,
        }

        try:
            self.html = requests.get(url=bc_dolar, params=self.parametros, timeout=31)
            print(f"Status de Requisição: {self.html.status_code}")
            self.html.raise_for_status()
            self.conversao_dados()

        except requests.HTTPError as mesage:
            print(f"Não foi possível completar a requisição devido ao erro: {mesage}")

    def conversao_dados(self):
        self.ibge_request = subprocess.run(
            [
                "wget",
                "https://ftp.ibge.gov.br/Estimativas_de_Populacao/Estimativas_2025/POP2025_20260113.xls",
            ]
        )
        bc_retorno = self.html.json()["value"]
        self.df = pd.DataFrame(bc_retorno)
        self.df.to_csv("cotacao_dolar.csv", index=False, encoding="utf-8-sig")
        print("Coleta finalizada com sucesso!")


Coleta_dados()
