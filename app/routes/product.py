from fastapi import HTTPException, status, APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session

from app.core.security import get_current_user_dependency
from app.database import get_db
from app.models.product import Product
from app.models.user import User
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_products(
        product: ProductCreate, db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user_dependency)
):

    db_product = Product(
        name=product.name,
        price=product.price
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product

@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

@router.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductCreate):
    for index, existing_product in enumerate(products):
        if existing_product["id"] == product_id:

            updated_product = {
                "id": product_id,
                "name": product.name,
                "price": product.price
            }

            products[index] = updated_product
            return updated_product

    raise HTTPException(status_code=404, detail="Product not found")

@router.patch("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate):
    for index, existing_product in enumerate(products):
        if existing_product["id"] == product_id:

            # only update provided fields
            if product.name is not None:
                existing_product["name"] = product.name

            if product.price is not None:
                existing_product["price"] = product.price

            products[index] = existing_product
            return existing_product

    raise HTTPException(status_code=404, detail="Product not found")