from db import supabase
import os

ADMIN_ID = int(os.getenv("ADMIN_ID", 0))

def check_admin(user_id: int) -> bool:
    # چک کردن ادمین اصلی
    if user_id == ADMIN_ID:
        return True
    res = supabase.table("admins").select("*").eq("id", user_id).execute()
    return bool(res.data)

def check_sudo(user_id: int) -> bool:
    if user_id == ADMIN_ID:
        return True
    res = supabase.table("sudo_users").select("*").eq("id", user_id).execute()
    return bool(res.data)
