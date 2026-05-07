

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e2e07499e6c2483a9a9e23166a32c0ad-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgxNDUzOTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwMWI5LTY2MDEtNzIyNC05NjY2LTc1ZWYwMzBiYzk1ZSJdfSwicnciOnsibnMiOlsiMDE5ZTAxYjktNjYwMS03MjI0LTk2NjYtNzVlZjAzMGJjOTVlIl19fSwicmlkIjoiYzAyMzExN2UtZWU3Ny00NWM0LWI3ZmItODJmYTg1M2M5ODM1In0.8gEIw1f98xFBVk6_ZndN7R5gK5c-fOWUYeb1o6y0kiFdM73PW5xXDajzjqEUbfr7EqyJhnXHyjnQfh9mitNzCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

