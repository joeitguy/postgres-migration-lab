# config/db_config.py
# Holds connection strings for both source and target databases

SRC_CONN = "postgresql://src_user:src_pass@localhost:5433/src_db"
TGT_CONN = "postgresql://tgt_user:tgt_pass@localhost:5434/tgt_db"