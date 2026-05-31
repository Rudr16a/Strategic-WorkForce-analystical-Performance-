from sqlalchemy import create_engine
import pandas as pd

df = pd.read_csv("employees.csv")

engine = create_engine(
    "postgresql://postgres:123456@localhost:5433/workforce_analytics"
)

df.to_sql(
    "employees",
    engine,
    if_exists="replace",   # IMPORTANT
    index=False
)

print("Data Loaded Successfully!")