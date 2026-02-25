from sqlalchemy import Column,Integer,String
from database import Base

class Computer(Base):
    __tablename__ = "computers"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    description=Column(String)
    price=int