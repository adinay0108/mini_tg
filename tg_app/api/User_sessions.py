from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from tg_app.database.db import SessionLocal
from tg_app.database.models import UserSession as UserSession
from tg_app.database.schema import (
    UserSessionInputSchema,
    UserSessionOutSchema
)

US_session_router = APIRouter(
    prefix='/sessions',
    tags=['Sessions_CRUD']
)


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@US_session_router.post(
    '/',
    response_model=UserSessionOutSchema
)
async def create_session(
    session: UserSessionInputSchema,
    db: Session = Depends(get_db)
):
    session_db = UserSession(**session.dict())

    db.add(session_db)
    db.commit()
    db.refresh(session_db)

    return session_db


@US_session_router.get(
    '/',
    response_model=List[UserSessionOutSchema]
)
async def session_list(
    db: Session = Depends(get_db)
):
    return db.query(UserSession).all()


@US_session_router.get(
    '/{session_id}',
    response_model=UserSessionOutSchema
)
async def session_detail(
    session_id: int,
    db: Session = Depends(get_db)
):
    session_db = db.query(UserSession).filter(
        UserSession.id == session_id
    ).first()

    if not session_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    return session_db


@US_session_router.put(
    '/{session_id}/'
)
async def update_session(
    session_id: int,
    session: UserSessionOutSchema,
    db: Session = Depends(get_db)
):
    session_db = db.query(UserSession).filter(
        UserSession.id == session_id
    ).first()

    if not session_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    for key, value in session.dict().items():
        setattr(session_db, key, value)

    db.commit()
    db.refresh(session_db)

    return {
        'message': 'Сессия обновлена'
    }


@US_session_router.delete(
    '/{session_id}/',
    response_model=dict
)
async def delete_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    session_db = db.query(UserSession).filter(
        UserSession.id == session_id
    ).first()

    if not session_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    db.delete(session_db)
    db.commit()

    return {
        'message': 'Сессия удалена'
    }