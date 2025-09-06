
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True) # [cite: 18]
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)


    products = relationship("Product", back_populates="seller")

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True) # [cite: 19]
    description = Column(String) # [cite: 19]
    price = Column(Float) # [cite: 19]
    category = Column(String, index=True) # [cite: 19]
    # In a real app, this would be a URL to cloud storage like S3 or Cloudinary.
    image_url = Column(String, default="https://via.placeholder.com/300") # [cite: 19]

    seller_id = Column(Integer, ForeignKey("users.id"))
    seller = relationship("User", back_populates="products")