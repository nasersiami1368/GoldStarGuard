from aiogram import types
from db import supabase

async def media_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    # بررسی قفل‌ها
    if locks.get("photo_lock") and message.photo:
        await message.delete()
    if locks.get("video_lock") and message.video:
        await message.delete()
    if locks.get("gif_lock") and message.animation:
        await message.delete()
    if locks.get("file_lock") and message.document:
        await message.delete()

def register_handlers(dp, supabase_client=None):
    dp.message.register(media_handler)
