
from sqlalchemy.orm import Session
from . import models, schemas, security


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = security.get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user



def get_products(db: Session, skip: int = 0, limit: int = 100, category: [str] = None, search: [str] = None):
    query = db.query(models.Product)

    if category: # Category filtering logic [cite: 22]
        query = query.filter(models.Product.category == category)

    if search: # Keyword search logic [cite: 23]
        query = query.filter(models.Product.title.contains(search))

    return query.offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate, seller_id: int):
    db_product = models.Product(**product.model_dump(), seller_id=seller_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product(db: Session, product_id: int, product_data: schemas.ProductCreate):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if db_product:
        for key, value in product_data.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    return db_product

