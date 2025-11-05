import time
from .celery_app import celery

@celery.task(name="app.tasks.send_welcome_email")
def send_welcome_email(user_id: int, email: str, name: str):
    # Simulate I/O: call SES/SendGrid etc. Here we just sleep + return msg
    time.sleep(1)
    msg = f"Welcome {name}! (user_id={user_id}) email sent to {email}"
    print(msg)
    return {"ok": True, "message": msg}

@celery.task(name="app.tasks.recalculate_inventory")
def recalculate_inventory():
    # Here you'd read from DB or cache and recompute inventory numbers
    time.sleep(1)
    print("Inventory recalculated")
    return {"ok": True, "recalculated": True}
