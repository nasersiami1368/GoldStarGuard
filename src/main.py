import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from db import supabase, register_user
from utils.helpers import get_lang
from src.commands import admin, warn, filter as filter_cmd, settings
from src.locks import media, links, flood, members, contact, inline, selfie, chat, forward, sticker
import json

# بارگذاری متغیرهای محیطی
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
PRIVATE_GROUP_ID = int(os.getenv("PRIVATE_GROUP_ID"))

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# بارگذاری زبان‌ها
with open("src/i18n/fa.json", "r", encoding="utf-8") as f:
    LANG_FA = json.load(f)
with open("src/i18n/en.json", "r", encoding="utf-8") as f:
    LANG_EN = json.load(f)

# ثبت کاربر در Supabase
async def ensure_user(message: Message):
    user_id = message.from_user.id
    await register_user(user_id)

# شروع ربات و چک جوین اجباری
@dp.message(Command("start"))
async def cmd_start(message: Message):
    await ensure_user(message)
    try:
        member = await bot.get_chat_member(PRIVATE_GROUP_ID, message.from_user.id)
        if member.status in ["left", "kicked"]:
            await message.reply(f"لطفا ابتدا عضو گروه {PRIVATE_GROUP_ID} شوید: {os.getenv('BOT_LINK')}")
            return
    except:
        await message.reply(f"لطفا ابتدا عضو گروه {PRIVATE_GROUP_ID} شوید: {os.getenv('BOT_LINK')}")
        return

    lang = get_lang(message.from_user.id)
    text = LANG_FA["START_MSG"] if lang == "fa" else LANG_EN["START_MSG"]
    await message.reply(text)

# ثبت تمام دستورات
admin.register_handlers(dp, supabase)
warn.register_handlers(dp, supabase)
filter_cmd.register_handlers(dp, supabase)
settings.register_handlers(dp, supabase)

# ثبت تمام قفل‌ها
media.register_handlers(dp, supabase)
links.register_handlers(dp, supabase)
flood.register_handlers(dp, supabase)
members.register_handlers(dp, supabase)
contact.register_handlers(dp, supabase)
inline.register_handlers(dp, supabase)
selfie.register_handlers(dp, supabase)
chat.register_handlers(dp, supabase)
forward.register_handlers(dp, supabase)
sticker.register_handlers(dp, supabase)

# اجرا
if __name__ == "__main__":
    import uvloop
    asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
    dp.run_polling(bot)
