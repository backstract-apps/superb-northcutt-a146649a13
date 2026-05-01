

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-006bd97fea624f32a20bcdceb7ec46bf-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2Njk2NDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlNTVlLTA0MDEtNzk5ZS1iMzQ1LTg0NzdjMzQxMDlkNyJdfSwicnciOnsibnMiOlsiMDE5ZGU1NWUtMDQwMS03OTllLWIzNDUtODQ3N2MzNDEwOWQ3Il19fSwicmlkIjoiOWU3ZDVhNGMtNzE4ZC00MWU5LWFkMjktNTZlMGU3ZWU4NWEyIn0.z8Nnp5nJf-G0YfzpK570AatzvQhAksZJImK6loO0ASerpjx-IZz5irOqRI1Y9RlpAnMUDgSX8DgMI8pezO5UCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

