from fastapi import FastAPI
app = FastAPI(title='aaaa')
fake_db ={"sales":{
  "region": "Europe",
  "product": "Tablet",
  "quantity": 10,
  "revenue": 5000
},}

@app.get("/")
def root():
    return {"message": "FastAPI is running!"}

@app.get("/sales")
def get_sales():
    return fake_db["sales"]

@app.post("/sales")
def add_sale(sale: dict):
    fake_db["sales"].append(sale)
    return {"message": "Sale added!", "data": sale}