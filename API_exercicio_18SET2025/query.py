#pip install streamlit
#pip install mysql-connector-python

import mysql.connector
import pandas as pd

# TODAS AS INFORMAÇÕES E PARÂMETROS DA MINHA CONSULTA
def conexao(query):
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port="3306",
        user="root",
        password="Senai@134",
        db="dbcarro"
    )

# TODAS AS INFORMAÇÕES E PARÂMETROS DO RETORNO DA SUA BASE DE DADOS (RESULTADO)
    dataframe = pd.read_sql(query, conn)
    # EXECUTAR O SQL E ARMAZENAR O RESULTADO NO DATAFRAME
    conn.close()

    return dataframe