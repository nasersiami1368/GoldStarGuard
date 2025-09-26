from aiogram import types
from aiogram.filters import Command
from utils.permissions import check_admin
from db import supabase

# اضافه کردن کلمه به فیلتر
async def cmd_addfilter(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        word = message.text.partition(" ")[2].strip()
        if word:
            supabase.table("filters").insert({"word": word}).execute()
            await message.reply(f"کلمه '{word}' به فیلتر اضافه شد.")
        else:
            await message.reply("لطفا یک کلمه وارد کنید.")
    except:
        await message.reply("مشکلی پیش آمد.")

# حذف کلمه از فیلتر
async def cmd_remfilter(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        word = message.text.partition(" ")[2].strip()
        supabase.table("filters").delete().eq("word", word).execute()
        await message.reply(f"کلمه '{word}' از فیلتر حذف شد.")
    except:
        await message.reply("مشکلی پیش آمد.")

# نمایش لیست کلمات فیلتر
async def cmd_filterlist(message: types.Message):
    words = supabase.table("filters").select("*").execute()
    if words.data:
        text = "\n".join([w["word"] for w in words.data])
        await message.reply(f"لیست کلمات فیلتر:\n{text}")
    else:
        await message.reply("هیچ کلمه‌ای در فیلتر وجود ندارد.")

# پاک کردن تمام فیلترها
async def cmd_cleanfilterlist(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    supabase.table("filters").delete().execute()
    await message.reply("تمام کلمات فیلتر پاک شدند.")

# ثبت هندلرها
def register_handlers(dp, supabase_client=None):
    dp.message.register(cmd_addfilter, Command("addfilter"))
    dp.message.register(cmd_remfilter, Command("remfilter"))
    dp.message.register(cmd_filterlist, Command("filterlist"))
    dp.message.register(cmd_cleanfilterlist, Command("cleanfilterlist"))
