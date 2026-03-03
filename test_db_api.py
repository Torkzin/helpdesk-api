from sqlalchemy import text
from app.core.database import engine

with engine.connect() as conn:
    print("OK: conectou")
    print(conn.execute(text("SELECT DATABASE()")).fetchall())
    print(conn.execute(text("SHOW TABLES")).fetchall())