from aiogram import types
from aiogram.filters import Command
from utils.permissions import check_admin
from db import supabase

# اخطار دادن
async def cmd_warn(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        res = supabase.table("warnings").select("*").eq("user_id", user_id).execute()
        if res.data:
            count = res.data[0]["count"] + 1
            supabase.table("warnings").update({"count": count}).eq("user_id", user_id).execute()
        else:
            count = 1
            supabase.table("warnings").insert({"user_id": user_id, "count": 1}).execute()
        await message.reply(f"کاربر {user_id} اخطار گرفت. تعداد: {count}")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

# حداکثر اخطار
async def cmd_maxwarn(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        max_warn = int(message.text.split()[1])
        supabase.table("settings").update({"max_warn": max_warn}).eq("group_id", message.chat.id).execute()
        await message.reply(f"حداکثر تعداد اخطار تنظیم شد: {max_warn}")
    except:
        await message.reply("لطفا عدد معتبر وارد کنید.")

# پاک کردن اخطارها
async def cmd_remwarn(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        supabase.table("warnings").delete().eq("user_id", user_id).execute()
        await message.reply(f"تمام اخطارهای کاربر {user_id} پاک شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

# ثبت هندلرها
def register_handlers(dp, supabase_client=None):
    dp.message.register(cmd_warn, Command("warn"))
    dp.message.register(cmd_maxwarn, Command("maxwarn"))
    dp.message.register(cmd_remwarn, Command("remwarn"))
