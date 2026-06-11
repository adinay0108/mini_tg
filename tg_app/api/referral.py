from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from tg_app.database.models import Referral
from tg_app.database.schema import (
    ReferralInputSchema,
    ReferralOutSchema
)
from tg_app.database.db import SessionLocal


referral_router = APIRouter(
    prefix='/referrals',
    tags=['Referrals_CRUD']
)


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@referral_router.post(
    '/',
    response_model=ReferralOutSchema
)
async def referral_create(
    referral: ReferralInputSchema,
    db: Session = Depends(get_db)
):
    referral_db = Referral(**referral.dict())

    db.add(referral_db)
    db.commit()
    db.refresh(referral_db)

    return referral_db


@referral_router.get(
    '/',
    response_model=List[ReferralOutSchema]
)
async def referral_list(
    db: Session = Depends(get_db)
):
    return db.query(Referral).all()


@referral_router.get(
    '/{referral_id}',
    response_model=ReferralOutSchema
)
async def referral_detail(
    referral_id: int,
    db: Session = Depends(get_db)
):
    referral_db = db.query(Referral).filter(
        Referral.id == referral_id
    ).first()

    if not referral_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    return referral_db


@referral_router.put(
    '/{referral_id}/'
)
async def update_referral(
    referral_id: int,
    referral: ReferralInputSchema,
    db: Session = Depends(get_db)
):
    referral_db = db.query(Referral).filter(
        Referral.id == referral_id
    ).first()

    if not referral_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    for referral_key, referral_value in referral.dict().items():
        setattr(
            referral_db,
            referral_key,
            referral_value
        )

    db.commit()
    db.refresh(referral_db)

    return {
        'message': 'Реферал обновлен'
    }


@referral_router.delete(
    '/{referral_id}/',
    response_model=dict
)
async def delete_referral(
    referral_id: int,
    db: Session = Depends(get_db)
):
    referral_db = db.query(Referral).filter(
        Referral.id == referral_id
    ).first()

    if not referral_db:
        raise HTTPException(
            detail='Нет такой информации',
            status_code=400
        )

    db.delete(referral_db)
    db.commit()

    return {
        'message': 'Реферал удален'
    }