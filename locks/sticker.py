from aiogram import types
from db import supabase

async def sticker_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    if locks.get("sticker_lock") and message.sticker:
        await message.delete()

def register_handlers(dp, supabase_client=None):
    dp.message.register(sticker_handler)
