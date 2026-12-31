import sqlite3
from fastapi import FastAPI, Request
from database import init_db, DB_NAME

app = FastAPI()
init_db()




@app.get("/")
def home():
    return {"message": "This is Database seperation"}

@app.post("/product")
async def create_product(req:Request):
    data = await req.json()

    id = data.get("id")
    name = data.get("name")
    price = data.get("price")

    try:
        connection = sqlite3.connect(DB_NAME)
        cursor = connection.execute("INSERT INTO products (id, name, price) VALUES (?,?,?)", (id, name.strip(), price),)
        connection.commit()

        return data
    finally:
        connection.close()
