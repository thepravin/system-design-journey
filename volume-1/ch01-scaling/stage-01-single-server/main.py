from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mouse", "price": 500},
    {"id": 3, "name": "Keyboard", "price": 1500},
]


@app.get('/')
def home():
    return {"message":"This is Single Server Application."}


@app.get('/health')
def health_check():
    return {"staus": "healty"}

@app.get("/products")
def get_products():
    return products