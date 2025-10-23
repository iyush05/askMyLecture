from sqlalchemy import Column, String
from sqlalchemy.orm import DeclarativeBase
from utils.db import Base
import uuid


class Base(DeclarativeBase):
    pass 

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

