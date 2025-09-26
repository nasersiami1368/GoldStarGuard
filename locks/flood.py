from aiogram import types
from db import supabase
import time

user_times = {}

async def flood_handler(message: types.Message):
    group_id = message.chat.id
    user_id = message.from_user.id

    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    if locks.get("flood_lock"):
        limit = locks.get("flood_limit", 5)
        interval = locks.get("flood_interval", 10)

        now = time.time()
        if user_id not in user_times:
            user_times[user_id] = []
        user_times[user_id] = [t for t in user_times[user_id] if now - t < interval]
        user_times[user_id].append(now)

        if len(user_times[user_id]) > limit:
            await message.delete()
