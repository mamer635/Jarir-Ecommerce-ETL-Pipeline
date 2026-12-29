
import pandas as pd
from sqlalchemy import create_engine, text

# 1. Database Configuration
DB_USER = "postgres"
DB_PASSWORD = "admin"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ecommerce_db"

# 2. Read CSV
df = pd.read_csv("clean_products.csv")

# 3. Connect to PostgreSQL
engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# 4. Load Data
df.to_sql(
    name="products",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")

# 5. Verify Data
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT COUNT(*) FROM products")
    )

    print("Total products in database:", result.scalar())

engine.dispose()
