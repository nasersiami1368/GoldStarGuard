from aiogram import types
from db import supabase

async def members_handler(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("locks").select("*").eq("group_id", group_id).execute()
    if not settings.data:
        return
    locks = settings.data[0]

    # اد ممبر
    if locks.get("add_lock") and message.new_chat_members:
        for member in message.new_chat_members:
            await message.chat.kick(member.id)

    # ربات
    if locks.get("bot_lock") and message.new_chat_members:
        for member in message.new_chat_members:
            if member.is_bot:
                await message.chat.kick(member.id)

def register_handlers(dp, supabase_client=None):
    dp.message.register(members_handler)
