from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

# USER TABLE
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)
    is_active = Column(Integer, default=1)


# RECORD TABLE
class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    type = Column(String)   # income / expense
    category = Column(String)
    date = Column(Date)
    notes = Column(String)