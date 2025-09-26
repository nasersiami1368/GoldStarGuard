from aiogram import types
from aiogram.filters import Command
from utils.permissions import check_admin
from db import supabase

# نمایش تنظیمات گروه
async def cmd_settings(message: types.Message):
    group_id = message.chat.id
    settings = supabase.table("settings").select("*").eq("group_id", group_id).execute()
    if settings.data:
        s = settings.data[0]
        text = f"تنظیمات گروه:\nحداکثر اخطار: {s.get('max_warn', 3)}\nفلود: {s.get('flood_limit', 5)}\nزمان فلود: {s.get('flood_interval',10)} ثانیه"
        await message.reply(text)
    else:
        await message.reply("هیچ تنظیماتی برای این گروه ثبت نشده است.")

# ثبت هندلرها
def register_handlers(dp, supabase_client=None):
    dp.message.register(cmd_settings, Command("settings"))
