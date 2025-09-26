from supabase import create_client
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ثبت کاربر در Supabase
async def register_user(user_id: int):
    res = supabase.table("users").select("*").eq("id", user_id).execute()
    if not res.data:
        supabase.table("users").insert({"id": user_id}).execute()

# نمونه توابع اضافی
async def get_user(user_id: int):
    return supabase.table("users").select("*").eq("id", user_id).execute()

async def update_user(user_id: int, data: dict):
    supabase.table("users").update(data).eq("id", user_id).execute()
