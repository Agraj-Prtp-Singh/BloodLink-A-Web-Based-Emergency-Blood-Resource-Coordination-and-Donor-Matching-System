
from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.db.session import engine

app = FastAPI(
    title="BloodLink API",
    description="Emergency Blood Resource Coordination and Donor Matching System",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to BloodLink API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/db-health")
def database_health_check():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT PostGIS_Full_Version()")
            )

            postgis_version = result.scalar()

        return {
            "database": "connected",
            "postgis": "enabled",
            "postgis_version": postgis_version
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )
