from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from tg_app.database.models import Notification
from tg_app.database.schema import (
    NotificationInputSchema,
    NotificationOutSchema
)
from tg_app.database.db import SessionLocal


notification_router = APIRouter(
    prefix='/notifications',
    tags=['Notifications_CRUD']
)


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@notification_router.post(
    '/',
    response_model=NotificationOutSchema
)
async def notification_create(
    notification: NotificationInputSchema,
    db: Session = Depends(get_db)
):
    notification_db = Notification(**notification.dict())

    db.add(notification_db)
    db.commit()
    db.refresh(notification_db)

    return notification_db


@notification_router.get(
    '/',
    response_model=List[NotificationOutSchema]
)
async def notification_list(
    db: Session = Depends(get_db)
):
    return db.query(Notification).all()


@notification_router.get(
    '/{notification_id}',
    response_model=NotificationOutSchema
)
async def notification_detail(
    notification_id: int,
    db: Session = Depends(get_db)
):
    notification_db = db.query(Notification).filter(
        Notification.id == notification_id
    ).first()

    if not notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    return notification_db


@notification_router.put(
    '/{notification_id}/'
)
async def update_notification(
    notification_id: int,
    notification: NotificationInputSchema,
    db: Session = Depends(get_db)
):
    notification_db = db.query(Notification).filter(
        Notification.id == notification_id
    ).first()

    if not notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    for notification_key, notification_value in notification.dict().items():
        setattr(
            notification_db,
            notification_key,
            notification_value
        )

    db.commit()
    db.refresh(notification_db)

    return {
        'message': 'Уведомление обновлено'
    }


@notification_router.delete(
    '/{notification_id}/',
    response_model=dict
)
async def delete_notification(
    notification_id: int,
    db: Session = Depends(get_db)
):
    notification_db = db.query(Notification).filter(
        Notification.id == notification_id
    ).first()

    if not notification_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    db.delete(notification_db)
    db.commit()

    return {
        'message': 'Уведомление удалено'
    }