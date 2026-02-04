

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-59c5edcf7d2a4b5c84771673af05fc04-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAxODM2MzUsInAiOnsicm9hIjp7Im5zIjpbIjhhMjFkNTA1LWMxNzgtNDA1MS1hM2E4LTdlN2EzZGU4MDFhMyJdfSwicnciOnsibnMiOlsiOGEyMWQ1MDUtYzE3OC00MDUxLWEzYTgtN2U3YTNkZTgwMWEzIl19fSwicmlkIjoiZTBkOWQzYTgtNGUyOC00NzhkLTljYzYtMWJhNjJkNDNkMzQ2In0.NVRot_Xw6AdhzhkV4DtIlfXY1EEJ9W3N4AbUq4KA23wmdQRY4ZJG39zEWo6TLUbnfgDM4ucBtya6qvcpdfDTAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

