from pyspark.sql import SparkSession
import sys

# 1. Teste de Configuração Local (Se não ficar sublinhado de vermelho, o .venv tá ok)
print(f"Python Local: {sys.version}")

# 2. Inicialização da Sessão Spark (Padrão Databricks)
# Nota: No Databricks, a sessão 'spark' geralmente já existe, mas o getOrCreate garante
# que o código funcione tanto localmente (se configurado) quanto remotamente.
spark = SparkSession.builder.appName("TesteVSCode").getOrCreate()

# 3. Teste de Processamento (Cria um DataFrame simples)
dados = [("Databricks", 10), ("VS Code", 20), ("Community", 30)]
colunas = ["Ferramenta", "Nota"]

df = spark.createDataFrame(dados, colunas)

print("--- DataFrame Criado com Sucesso ---")
df.show()