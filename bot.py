import os
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Get token from environment variable
TOKEN = os.environ.get("TOKEN")
CHANNEL_USERNAME = "@yourchannelusername"  # replace with your channel username
YOUTUBE_LINK = "https://youtube.com/yourchannel"  # replace with your YouTube channel

# --- Command Handlers ---
def start(update, context):
    update.message.reply_text(
        "👋 Welcome! Send me your funny videos and I’ll share them on our channel!\n"
        f"🎥 Don’t forget to subscribe to my YouTube: {YOUTUBE_LINK}"
    )

def help_command(update, context):
    update.message.reply_text(
        "📩 Send a funny video → I’ll post it on our channel\n"
        "🎥 /youtube → Get my YouTube link\n"
        "ℹ️ /about → Info about this bot"
    )

def about(update, context):
    update.message.reply_text("🤖 I collect funny videos and share them with the community!")

def youtube(update, context):
    update.message.reply_text(f"🎥 Subscribe here: {YOUTUBE_LINK}")

# --- Video Handler ---
def handle_video(update, context):
    file = update.message.video
    if file:
        context.bot.forward_message(
            chat_id=CHANNEL_USERNAME,
            from_chat_id=update.message.chat_id,
            message_id=update.message.message_id
        )
        update.message.reply_text(
            f"😂 Thanks! Your video was sent to {CHANNEL_USERNAME}!\n"
            f"👉 Don’t forget to subscribe: {YOUTUBE_LINK}"
        )

# --- Block Non-Videos ---
def block_non_videos(update, context):
    update.message.reply_text("⚠️ Please send a video only. Other content is not allowed.")

# --- Main ---
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help_command))
    dp.add_handler(CommandHandler("about", about))
    dp.add_handler(CommandHandler("youtube", youtube))
    dp.add_handler(MessageHandler(Filters.video, handle_video))
    dp.add_handler(MessageHandler(~Filters.video, block_non_videos))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
