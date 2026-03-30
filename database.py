

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f719ba6d07bc4b8e8a696ad52d77d756-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NDk4ODMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZDRiLWViMDEtN2IyNy1iYWIyLTBjNTM2ZTZlZDc5NSJdfSwicnciOnsibnMiOlsiMDE5ZDNkNGItZWIwMS03YjI3LWJhYjItMGM1MzZlNmVkNzk1Il19fSwicmlkIjoiNzQ3YTg4MGQtZTg3Ny00MWVmLTllYzAtNmM5ZTIyZjcyZmRhIn0.XIg-w_Q5EwRjEjd7aPZGglscc_7BgmjFOoSw_BxpZsnQ50lmWIfIWjwDIOdg_u2Z5_gesUuLjygWVJfAvfTJAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

