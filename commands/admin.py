from aiogram import types
from aiogram.filters import Command
from utils.permissions import check_admin, check_sudo
from db import supabase
from src.main import bot

# -----------------------------
# بن و آنبن کاربران
# -----------------------------
async def cmd_ban(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        await message.chat.kick(user_id)
        await message.reply(f"کاربر {user_id} بن شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_unban(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        await message.chat.unban(user_id)
        await message.reply(f"کاربر {user_id} از بن خارج شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_gban(message: types.Message):
    if not check_sudo(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        supabase.table("global_ban").insert({"id": user_id}).execute()
        await message.reply(f"کاربر {user_id} به صورت جهانی بن شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_guban(message: types.Message):
    if not check_sudo(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        supabase.table("global_ban").delete().eq("id", user_id).execute()
        await message.reply(f"کاربر {user_id} از بن جهانی خارج شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

# -----------------------------
# پروموت / دیموت کاربران
# -----------------------------
async def cmd_promote(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        await message.chat.promote(user_id, can_manage_chat=True, can_delete_messages=True)
        await message.reply(f"کاربر {user_id} ادمین شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_demote(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        await message.chat.promote(user_id, can_manage_chat=False, can_delete_messages=False)
        await message.reply(f"کاربر {user_id} از ادمینی خارج شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

# -----------------------------
# مدیریت سودو
# -----------------------------
async def cmd_addsudo(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        supabase.table("sudo_users").insert({"id": user_id}).execute()
        await message.reply(f"کاربر {user_id} به سودو اضافه شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_remsudo(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        user_id = int(message.text.split()[1])
        supabase.table("sudo_users").delete().eq("id", user_id).execute()
        await message.reply(f"کاربر {user_id} از سودو حذف شد.")
    except:
        await message.reply("لطفا آیدی معتبر وارد کنید.")

async def cmd_sudolist(message: types.Message):
    users = supabase.table("sudo_users").select("*").execute()
    if not users.data:
        await message.reply("هیچ سودویی ثبت نشده است.")
        return
    text = "\n".join([str(u["id"]) for u in users.data])
    await message.reply(f"لیست سودوها:\n{text}")

# -----------------------------
# پاک کردن ربات‌ها و پیام‌ها
# -----------------------------
async def cmd_clean_bots(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    members = await message.chat.get_members()
    for member in members:
        if member.user.is_bot:
            try:
                await message.chat.kick(member.user.id)
            except:
                continue
    await message.reply("تمام ربات‌های گروه پاک شدند.")

async def cmd_del(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    try:
        count = int(message.text.split()[1])
        messages = await message.chat.get_history(limit=count)
        for msg in messages:
            try:
                await msg.delete()
            except:
                continue
        await message.reply(f"{count} پیام پاک شد.")
    except:
        await message.reply("لطفا عدد معتبر وارد کنید.")

# -----------------------------
# ارسال پیام همگانی
# -----------------------------
async def cmd_broadcast(message: types.Message):
    if not check_admin(message.from_user.id):
        await message.reply("شما دسترسی ندارید!")
        return
    text = message.text.partition(' ')[2]
    if not text:
        await message.reply("لطفا متن پیام همگانی را وارد کنید.")
        return
    users = supabase.table("users").select("id").execute()
    for user in users.data:
        try:
            await bot.send_message(user["id"], text)
        except:
            continue
    await message.reply("پیام همگانی ارسال شد.")

# -----------------------------
# ثبت همه هندرها
# -----------------------------
def register_handlers(dp, supabase_client=None):
    dp.message.register(cmd_ban, Command("ban"))
    dp.message.register(cmd_unban, Command("unban"))
    dp.message.register(cmd_gban, Command("gban"))
    dp.message.register(cmd_guban, Command("guban"))
    dp.message.register(cmd_promote, Command("promote"))
    dp.message.register(cmd_demote, Command("demote"))
    dp.message.register(cmd_addsudo, Command("addsudo"))
    dp.message.register(cmd_remsudo, Command("remsudo"))
    dp.message.register(cmd_sudolist, Command("sudolist"))
    dp.message.register(cmd_clean_bots, Command("cleanbots"))
    dp.message.register(cmd_del, Command("del"))
    dp.message.register(cmd_broadcast, Command("broadcast"))
