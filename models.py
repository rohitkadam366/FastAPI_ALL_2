from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base
from sqlalchemy.orm import relationship


class Blog(Base):
    __tablename__ = "Blog"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    city = Column(String)

    user_id = Column(Integer,ForeignKey("User.id"))

    owner = relationship("User",back_populates="blogs")


class User(Base):
    __tablename__ = "User"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(50),nullable=False)
    email = Column(String(50),nullable=False)
    password = Column(String(50),nullable=False)

    blogs = relationship("Blog",back_populates="owner")


