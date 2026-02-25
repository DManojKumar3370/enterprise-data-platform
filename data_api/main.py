import os
import psycopg2
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

app = FastAPI()

JWT_SECRET = os.getenv("DATA_API_JWT_SECRET", "CHANGE_ME_SECRET")
JWT_ALGO = "HS256"

WAREHOUSE_DB_NAME = os.getenv("WAREHOUSE_DB_NAME", "warehouse_db")
WAREHOUSE_DB_USER = os.getenv("WAREHOUSE_DB_USER", "warehouse_user")
WAREHOUSE_DB_PASSWORD = os.getenv("WAREHOUSE_DB_PASSWORD", "warehouse_password")
WAREHOUSE_DB_HOST = os.getenv("WAREHOUSE_DB_HOST", "postgres-warehouse")
WAREHOUSE_DB_PORT = int(os.getenv("WAREHOUSE_DB_PORT", "5432"))

security = HTTPBearer()


def get_db_conn():
    return psycopg2.connect(
        dbname=WAREHOUSE_DB_NAME,
        user=WAREHOUSE_DB_USER,
        password=WAREHOUSE_DB_PASSWORD,
        host=WAREHOUSE_DB_HOST,
        port=WAREHOUSE_DB_PORT,
    )


@app.get("/health")
def health():
    try:
        with get_db_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()
        return {"status": "ok"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}


def get_current_role(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGO])
        role = payload.get("role")
        if role is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Role not found in token",
            )
        return role
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )


@app.get("/api/v1/sales/daily")
def get_daily_sales(role: str = Depends(get_current_role)):
    if role not in ("analyst", "admin"):
        raise HTTPException(status_code=403, detail="Forbidden")

    # Placeholder response – will later query fact_daily_sales
    data = [
        {
            "date": "2024-01-01",
            "product_name": "Product A",
            "total_revenue": 100.0,
        }
    ]
    return {"data": data, "count": len(data)}


@app.get("/api/v1/reviews/raw")
def get_raw_reviews(role: str = Depends(get_current_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")

    # Placeholder response – later connect to reviews data
    data = [
        {
            "product_id": 1,
            "review_text": "Excellent product",
        }
    ]
    return {"data": data, "count": len(data)}
