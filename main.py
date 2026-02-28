from fastapi import FastAPI, Depends
from models import Product
from database import engine, session
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to FastAPI"

products = [
    Product(id=1, name= "phone", description="budget phone", price=26, quantity=45),
    Product(id=2 ,name= "laptop", description="Gaming Laptop", price=260, quantity=5),
    Product(id=5 ,name= "book", description="white note", price=1.2, quantity=87),
    Product(id=6 ,name= "pen", description="blue ink", price=0.8, quantity=50),
]

def get_db():
    db = session()
    try: 
        yield db
    finally: 
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count

    if count == 0 :
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):

    db_products = db.query(database_models.Product).all()
    #db = session
    #db.query() #db connect 
    #db query
    return db_products

@app.get("/products/{id}")
def single_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
            return db_product
    return "product not found"

@app.post("/products/{id}")
def add_products(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()    
    return products

@app.put("/products/{id}")
def update_products(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return "Product not found"

@app.delete("/products/{id}")
def delete_products(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found"