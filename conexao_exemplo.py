from sqlalchemy import create_engine

usuario = "SEU_USUARIO"
senha = "SUA_SENHA"
host = "localhost"
porta = "5432"
banco = "analise_vendas_olist"

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
)