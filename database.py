

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a65678b45ed047499d1e8305bc723bce-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMzQxMzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ODQ3LTVkMDEtNzE1Yi1iZjZiLWFiODRhMTY3MjUyNCJdfSwicnciOnsibnMiOlsiMDE5ZDQ4NDctNWQwMS03MTViLWJmNmItYWI4NGExNjcyNTI0Il19fSwicmlkIjoiYmRmZDk3YTgtNmQzZi00OTk5LThlNWYtNjcxODk0NTBhYTRiIn0.URcHPKzz-sMsHDF4qzAoBg9Fp4uBIAhgrli1D8shmaUB9MPz9gUJ4488827XZW9JRNJecv6hvSjvMut_CK01DA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

