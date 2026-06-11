from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class UserInputSchema(BaseModel):
    telegram_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    language_code: Optional[str] = None


class UserOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    telegram_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    language_code: Optional[str] = None
    is_premium: bool
    is_admin: bool
    created_at: datetime


class UserSessionInputSchema(BaseModel):
    user_id: int
    access_token: str
    refresh_token: str


class UserSessionOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    access_token: str
    refresh_token: str
    created_at: datetime


class ReferralInputSchema(BaseModel):
    user_id: int
    invited_user_id: int


class ReferralOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    invited_user_id: int
    created_at: datetime


class NotificationInputSchema(BaseModel):
    title: str
    message: str


class NotificationOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    message: str
    created_at: datetime


class UserNotificationInputSchema(BaseModel):
    user_id: int
    notification_id: int


class UserNotificationOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    notification_id: int
    is_read: bool
