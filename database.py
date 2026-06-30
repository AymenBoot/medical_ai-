from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# =========================
# DATABASE URL
# =========================

DATABASE_URL = "mysql+pymysql://root:12345@localhost/medical_agent"
SQLITE_FALLBACK_URL = "sqlite:///./medical_agent.db"

# =========================
# ENGINE & TEST CONNECTION
# =========================

try:
    engine = create_engine(DATABASE_URL)
    connection = engine.connect()
    print("Connexion MySQL reussie !")
    connection.close()
except Exception as e:
    print("Erreur connexion MySQL, bascule automatique sur SQLite...")
    print(e)
    DATABASE_URL = SQLITE_FALLBACK_URL
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()