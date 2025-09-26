from aiogram import types
from db import supabase

async def chat_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    if locks.get("chat_lock"):
        await message.delete()

def register_handlers(dp, supabase_client=None):
    dp.message.register(chat_handler)

