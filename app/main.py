from fastapi import FastAPI
from app.routes.product import router as product_router
from app.routes.user import router as user_router
from app.database import engine, Base
from app.models import product, user

app = FastAPI(title="Product API")

print("Creating tables...")
Base.metadata.create_all(bind=engine)
print("Tables created")

app.include_router(product_router)
app.include_router(user_router)
