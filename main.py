import os
import asyncio
import traceback

from aiohttp import web
from pyrogram import Client, filters, idle
from pyrogram.errors import RPCError

API_ID = 33603340
API_HASH = "0f1a7f670519f9e44d0d7fdb6aa8efba"
BOT_TOKEN = "7874642792:AAF08vl1-qcMUHOIUZrL5IwJS1A7zoD5ucw"

# FIX FOR PYTHON 3.12–3.14
asyncio.set_event_loop(asyncio.new_event_loop())

app = Client(
    "my_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    in_memory=True
)

# Debug logging
print("📌 DEBUG: Script Started")

@app.on_message(filters.command("start") & filters.private)
async def start_cmd(client, message):
    try:
        await message.reply_text("Hello! Bot is alive.")
    except Exception as e:
        print("❌ ERROR in /start =", e)


async def start_web():
    async def handle(request):
        return web.Response(text="Bot Running")
    
    server = web.Application()
    server.router.add_get("/", handle)

    runner = web.AppRunner(server)
    await runner.setup()
    port = int(os.getenv("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"🌍 Web server running on port {port}")


async def main():
    try:
        print("🚀 Starting web server")
        await start_web()

        print("🤖 Starting Telegram Bot…")
        await app.start()

        print("🟢 BOT ONLINE!")
        await idle()
        
    except RPCError as e:
        print("💥 Telegram RPC Error:", e)

    except Exception as e:
        print("❌ FATAL ERROR:", e)
        traceback.print_exc()

    finally:
        await app.stop()


if __name__ == "__main__":
    try:
        asyncio.get_event_loop().run_until_complete(main())
    except Exception as e:
        print("❌ MAIN CRASH:", e)
        traceback.print_exc()
