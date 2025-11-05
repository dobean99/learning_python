from fastapi import APIRouter, HTTPException, Depends, Query, status
from itertools import count
from typing import Dict
from ..schemas import ProductCreate, ProductUpdate, ProductOut, Category

router = APIRouter(prefix="/products", tags=["Products"])

products_db: Dict[int, ProductOut] = {}
product_id_seq = count(1)

def pagination_params(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    return {"limit": limit, "offset": offset}

def get_product_or_404(product_id: int) -> ProductOut:
    product = products_db.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate):
    pid = next(product_id_seq)
    product = ProductOut(id=pid, **payload.model_dump())
    products_db[pid] = product
    return product

@router.get("/", response_model=list[ProductOut])
def list_products(
    category: Category | None = None,
    min_price: float | None = Query(None, ge=0),
    max_price: float | None = Query(None, ge=0),
    in_stock: bool | None = None,
    pag=Depends(pagination_params),
):
    items = list(products_db.values())
    if category:
        items = [p for p in items if p.category == category]
    if min_price is not None:
        items = [p for p in items if p.price >= min_price]
    if max_price is not None:
        items = [p for p in items if p.price <= max_price]
    if in_stock is not None:
        items = [p for p in items if p.in_stock == in_stock]
    start, end = pag["offset"], pag["offset"] + pag["limit"]
    return items[start:end]

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int):
    return get_product_or_404(product_id)

@router.patch("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, payload: ProductUpdate):
    product = get_product_or_404(product_id)
    updated = product.model_copy(update=payload.model_dump(exclude_unset=True))
    products_db[product_id] = updated
    return updated

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    _ = get_product_or_404(product_id)
    del products_db[product_id]
