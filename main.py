import os
import asyncio
import traceback

from aiohttp import web
from pyrogram import Client, filters, idle
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

API_ID = 33603340
API_HASH = "0f1a7f670519f9e44d0d7fdb6aa8efba"
BOT_TOKEN = "7874642792:AAF08vl1-qcMUHOIUZrL5IwJS1A7zoD5ucw"

# FIX: Always create a new event loop (Python 3.12+ safe)
asyncio.set_event_loop(asyncio.new_event_loop())

app = Client(
    "my_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    in_memory=True
)

# /start command
@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):
    bot = await client.get_me()
    add_link = f"https://t.me/{bot.username}?startchannel=true&admin=invite_users"

    text = (
        f"👋 Hello {message.from_user.first_name}!\n"
        "Main ek Auto Request Approver Bot hoon.\n\n"
        "Use karne ke liye niche button dabayen ↓"
    )

    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("➕ Add Bot To Channel", url=add_link)]]
    )

    await message.reply_text(text, reply_markup=keyboard)

# /acceptall command
@app.on_message(filters.command("acceptall") & filters.admin)
async def accept_all(client, message):
    try:
        chat_id = message.chat.id
        m = await message.reply_text("Approving all pending requests...")
        await client.approve_all_chat_join_requests(chat_id)
        await m.edit("✅ All join requests approved!")
    except Exception as e:
        await message.reply_text(f"❌ Error: {e}")

# Web ping server for Render
async def start_web():
    async def handle(request):
        return web.Response(text="Bot is alive!")

    webapp = web.Application()
    webapp.router.add_get("/", handle)

    runner = web.AppRunner(webapp)
    await runner.setup()

    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def main():
    print("Starting web server...")
    await start_web()

    print("Starting Telegram bot...")
    await app.start()

    print("Bot is running!")
    await idle()

    await app.stop()

if __name__ == "__main__":
    try:
        asyncio.get_event_loop().run_until_complete(main())
    except Exception as e:
        print("FATAL ERROR:", e)
        traceback.print_exc()
