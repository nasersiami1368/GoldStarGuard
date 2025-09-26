import re
from aiogram import types
from db import supabase

LINK_REGEX = r"(https?://\S+)"

async def links_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    if locks.get("link_lock"):
        if re.search(LINK_REGEX, message.text or ""):
            await message.delete()

def register_handlers(dp, supabase_client=None):
    dp.message.register(links_handler)
