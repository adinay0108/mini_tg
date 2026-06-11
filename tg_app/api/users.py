# from gc import get_debug
# from fastapi import APIRouter, HTTPException, Depends
# from fastapi.openapi.utils import status_code_ranges
# from sqlalchemy.sql.functions import session_user
#
# from tg_app.database.models import User
# from tg_app.database.schema import UserOutSchema, UserInputSchema
# from tg_app.database.db import SessionLocal
# from sqlalchemy.orm import Session
# from typing import List
#
#
# user_router = APIRouter(prefix='/users', tags=['Users_CRUD'])
#
# async def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
#
# @user_router.post('/', response_model=UserOutSchema)
# async def user_create(user: UserInputSchema, db: Session = Depends(get_db)):
#     user_db = User(**user.dict())
#     db.add(user_db)
#     db.commit()
#     db.refresh(user_db)
#     return user_db
#
# @user_router.get('/', response_model=List[UserOutSchema])
# async def user_list( db: Session = Depends(get_db)):
#     return db.query(User).all()
#
# @user_router.get('/{user_id}', response_model=UserOutSchema)
# async def user_detail(user_id:int, db: Session = Depends(get_db)):
#     user_db = db.query(User).filter(User.id==user_id).first()
#
#
#     if not user_db:
#         raise HTTPException(detail='Нет такой информации', status_code=400)
#     return user_db
#
# @user_router.put('/{user_id}/')
# async def update_users(user_id: int, user: UserInputSchema,
#                           db: Session = Depends(get_db)):
#     user_db = db.query(User).filter(User.id == user_id).first()
#
#     if not user_db:
#         raise HTTPException(detail='Нет такой информации', status_code=400)
#     for user_key, user_value in user.dict().items():
#         setattr(User, user_key, user_value)
#
#     db.commit()
#     db.refresh(user_db)
#     return {'message': 'категории поменялсь'}
#
# @user_router.delete('/{user_id}/', response_model=dict)
# async def delete_users(user_id: int, db: Session = Depends(get_db)):
#     user_db = db.query(User).filter(User.id == user_id).first()
#
#     if not user_db:
#         raise HTTPException(detail='Нет такой информации', status_code=400)
#
#     db.delete(user_db)
#     db.commit()
#     return {'message': 'категории удалились'}

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from tg_app.database.models import User
from tg_app.database.schema import UserOutSchema, UserInputSchema
from tg_app.database.db import SessionLocal


user_router = APIRouter(prefix="/users", tags=["Users_CRUD"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.post("/", response_model=UserOutSchema)
def user_create(user: UserInputSchema, db: Session = Depends(get_db)):
    user_db = User(**user.model_dump())

    db.add(user_db)
    db.commit()
    db.refresh(user_db)

    return user_db


@user_router.get("/", response_model=List[UserOutSchema])
def user_list(db: Session = Depends(get_db)):
    return db.query(User).all()


@user_router.get("/{user_id}", response_model=UserOutSchema)
def user_detail(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()

    if not user_db:
        raise HTTPException(
            status_code=404,
            detail="Пользователь не найден"
        )

    return user_db


@user_router.put("/{user_id}/", response_model=UserOutSchema)
def update_users(
    user_id: int,
    user: UserInputSchema,
    db: Session = Depends(get_db)
):
    user_db = db.query(User).filter(User.id == user_id).first()

    if not user_db:
        raise HTTPException(
            status_code=404,
            detail="Пользователь не найден"
        )

    for user_key, user_value in user.model_dump().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)

    return user_db


@user_router.delete("/{user_id}/", response_model=dict)
def delete_users(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()

    if not user_db:
        raise HTTPException(
            status_code=404,
            detail="Пользователь не найден"
        )

    db.delete(user_db)
    db.commit()

    return {"message": "Пользователь удалён"}
