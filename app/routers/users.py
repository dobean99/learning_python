from fastapi import APIRouter, HTTPException, Depends, Query, status
from itertools import count
from typing import Dict
from ..schemas import UserCreate, UserUpdate, UserOut

router = APIRouter(prefix="/users", tags=["Users"])

users_db: Dict[int, UserOut] = {}
user_id_seq = count(1)

def pagination_params(
    limit: int = Query(10, ge=1, le=100, description="Max items per page"),
    offset: int = Query(0, ge=0, description="Items to skip"),
):
    return {"limit": limit, "offset": offset}

def get_user_or_404(user_id: int) -> UserOut:
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate):
    uid = next(user_id_seq)
    user = UserOut(id=uid, **payload.model_dump())
    users_db[uid] = user
    return user

@router.get("/", response_model=list[UserOut])
def list_users(
    q: str | None = Query(None, description="Search by name or email"),
    pag=Depends(pagination_params),
):
    items = list(users_db.values())
    if q:
        key = q.lower()
        items = [u for u in items if key in u.name.lower() or key in u.email.lower()]
    start, end = pag["offset"], pag["offset"] + pag["limit"]
    return items[start:end]

@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    return get_user_or_404(user_id)

@router.patch("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate):
    user = get_user_or_404(user_id)
    updated = user.model_copy(update=payload.model_dump(exclude_unset=True))
    users_db[user_id] = updated
    return updated

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    _ = get_user_or_404(user_id)
    del users_db[user_id]
