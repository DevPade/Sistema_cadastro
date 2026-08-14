import pandas as pd
from sqlalchemy import text
from conexao import engine

query = text("""
    SELECT *
    FROM clientes
    ORDER BY id_cliente
    LIMIT 10
""")

with engine.connect() as conn:

    df = pd.read_sql_query(query, conn)

print(df)