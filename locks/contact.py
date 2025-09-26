from aiogram import types
from db import supabase

async def contact_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    if locks.get("contact_lock") and message.contact:
        await message.delete()

def register_handlers(dp, supabase_client=None):
    dp.message.register(contact_handler)
