from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from tg_app.database.models import UserNotification
from tg_app.database.schema import (
    UserNotificationInputSchema,
    UserNotificationOutSchema
)
from tg_app.database.db import SessionLocal


user_notification_router = APIRouter(
    prefix='/user-notifications',
    tags=['UserNotifications_CRUD']
)


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_notification_router.post(
    '/',
    response_model=UserNotificationOutSchema
)
async def create_user_notification(
    user_notification: UserNotificationInputSchema,
    db: Session = Depends(get_db)
):
    user_notification_db = UserNotification(
        **user_notification.dict()
    )

    db.add(user_notification_db)
    db.commit()
    db.refresh(user_notification_db)

    return user_notification_db


@user_notification_router.get(
    '/',
    response_model=List[UserNotificationOutSchema]
)
async def user_notification_list(
    db: Session = Depends(get_db)
):
    return db.query(UserNotification).all()


@user_notification_router.get(
    '/{user_notification_id}',
    response_model=UserNotificationOutSchema
)
async def user_notification_detail(
    user_notification_id: int,
    db: Session = Depends(get_db)
):
    user_notification_db = db.query(
        UserNotification
    ).filter(
        UserNotification.id == user_notification_id
    ).first()

    if not user_notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    return user_notification_db


@user_notification_router.put(
    '/{user_notification_id}/'
)
async def update_user_notification(
    user_notification_id: int,
    user_notification: UserNotificationInputSchema,
    db: Session = Depends(get_db)
):
    user_notification_db = db.query(
        UserNotification
    ).filter(
        UserNotification.id == user_notification_id
    ).first()

    if not user_notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    for key, value in user_notification.dict().items():
        setattr(
            user_notification_db,
            key,
            value
        )

    db.commit()
    db.refresh(user_notification_db)

    return {
        'message': 'Запись обновлена'
    }


@user_notification_router.delete(
    '/{user_notification_id}/',
    response_model=dict
)
async def delete_user_notification(
    user_notification_id: int,
    db: Session = Depends(get_db)
):
    user_notification_db = db.query(
        UserNotification
    ).filter(
        UserNotification.id == user_notification_id
    ).first()

    if not user_notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    db.delete(user_notification_db)
    db.commit()

    return {
        'message': 'Запись удалена'
    }