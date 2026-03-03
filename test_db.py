from app.core.database import engine

try:
    with engine.connect() as connection:
        print("✅ Conectado ao MySQL com sucesso!")
except Exception as e:
    print("❌ Erro:", e)