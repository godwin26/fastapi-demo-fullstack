
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import Session, engine
import database_models
from sqlalchemy.orm import Session as SessionType
app = FastAPI()       #object

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products = [ 
    Product(id=1, name="Phone",description= "budget phone", price=99, quantity=10),
    Product(id=2, name="Laptop", description="gaming laptop", price=999,quantity= 6),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100)
]

def get_db():
    db = Session()
    try:
      yield db
    finally:
        db.close()

def init_db():
    db = Session()

    count = db.query(database_models.Product).count()
    
    if count == 0:
      for product in products:
        db.add(database_models.Product(**product.model_dump()))

    db.commit()
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    #db = session()
    #db.query()
    db_products = db.query(database_models.Product).all()

    return db_products
    #return products

@app.get("/product/{id}")         #here we are dynmically passing the id value
def get_product_by_id(id:int, db: Session = Depends(get_db)):
   # for product in products:        # to check the required product id is available it will return and for manual configuration
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()  # used to filter the required product by id, if multiple things are there and it will find the first one
    if db_product:
        return db_product
        
    return "product not found"

    # return products[id-1]             #here if we give 0 it will return first id thats why we given id-1 to get the required id

# to add the product

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):        # here we are getting product as Product type 
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
   # products.append(product)
    return product 

@app.put("/products/{id}")
def update_product(id :int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    #for i in range(len(products)):
       # if products[i].id == id:        #here we using id to check the product to update
        #    products[i] = product
         #   return "Product Added successfully"
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"

    else:
        return "No Product found"

@app.delete("/products")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
   # for i in range(len(products)):
    #    if products[i].id == id:
     #       del products[i]
     # return "Product deleted"
    if db_product:
        db.delete(db_product)
        db.commit()

    else:
        return "Product not found"
    

"""
from fastapi import FastAPI
from models import Product
from database import session
"""