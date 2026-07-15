import psycopg2
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from config.db_config import SRC_CONN, TGT_CONN

src_conn = psycopg2.connect(
    host="localhost", port=5433, dbname="src_db",
    user="src_user", password="src_pass"
)
tgt_conn = psycopg2.connect(
    host="localhost", port=5434, dbname="tgt_db",
    user="tgt_user", password="tgt_pass"
)

src_engine = create_engine(SRC_CONN)
tgt_engine = create_engine(TGT_CONN)

SrcSession = sessionmaker(bind=src_engine)
TgtSession = sessionmaker(bind=tgt_engine)

src = SrcSession()
tgt = TgtSession()

rows = src.execute(text("SELECT id, first_name, last_name, email, created_at FROM customers")).fetchall()
for r in rows:
    full_name = f"{r.first_name} {r.last_name}"
    tgt.execute(
    text("""
        INSERT INTO customers_new (full_name, email, signup_date)
        VALUES (:full_name, :email, :signup_date)
        """),
    {"full_name": full_name, "email": r.email, "signup_date": r.created_at}
)

tgt.commit()
print("Migration complete!")