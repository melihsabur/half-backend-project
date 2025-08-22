from sqlalchemy import Column, String, Boolean
from project.database import Base

class user(Base):
    __tablename__ = "users"

    username = Column(String, primary_key=True, index=True)
    password = Column(String, nullable =False)
    active = Column(String, default=True)