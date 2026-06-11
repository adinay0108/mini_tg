from fastapi import FastAPI
import uvicorn

from tg_app.api import (
    users,
    User_sessions,
    referral,
    notification,
    userNotification
)

app = FastAPI(title="Telegram Mini",)

app.include_router(users.user_router)
app.include_router(User_sessions.US_session_router)
app.include_router(referral.referral_router)
app.include_router(notification.notification_router)
app.include_router(userNotification.user_notification_router)


@app.get("/")
def root():
    return {
        "message": "Telegram Mini App API"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


if __name__ == "__main__":
    uvicorn.run(app, host='127.0.0.1', port=8001)