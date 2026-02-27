from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database, services

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/products", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    final_price = services.calculate_price(product.cost, product.margin)

    db_product = models.Product(
        name=product.name,
        cost=product.cost,
        margin=product.margin,
        final_price=final_price
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product

@router.get("/products")
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()