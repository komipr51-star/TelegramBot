from telegram import Update
from datetime import datetime
import sqlite3
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
 

class TelegramBot:
    def __init__(self,token):
        self.application = Application.builder().token(token).build()
        self._register_handlers()
        self._Bot_db()

    def _Bot_db(self):
        self.connection = sqlite3.connect("bot.db")
        self.cursor = self.connection.cursor()
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS bot (
                            id INTIGER PRIMARY KEY AUTOINCREMENT,
                            user_id INTIGER UNIQUE,
                            username TEXT,
                            first_name TEXT,
                            last_name TEXT,
                            date TIMESTAMP DEFULT CURRENT_TIMESTAMP
                        )""")
        self.connection.commit()

    def _register_handlers(self):
        """Register bot commands"""

        self.application.add_handler(CommandHandler("start",self.start))
        self.application.add_handler(CommandHandler("help",self.help))
        self.application.add_handler(CommandHandler("echo",self.echo))
        self.application.add_handler(CommandHandler("info",self.info))
        self.application.add_handler(CommandHandler("show_db",self.show_db))
        self.application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,self.handle_message))

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Hello✋ I am fibonacci_bot")

    async def help(self, update: Update, context:ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "Available commands:\n"
            "/start-Start the bot\n"
            "/help-show this help message\n"
            "/echo-Repeat your text\n"
            "/info-you can see the bot information\n")

    async def echo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if context.args:
            text = "".join(context.args)
            await update.message.reply_text(f"echo:{text}")
        else:
            await update.message.reply_text("Please provide text after the /echo command")

    async def info(self, update:Update, context:ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Im a telegram bot and the creator of me is komeil parsa and I can save the data and you can use my option")


            
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.message.from_user
        self.cursor.execute("""
             INSERT OR IGNORE INTO bot(user_id,username,first_name,last_name)
             VALUES (?,?,?,?)
        """,(user.id, user.username, user.first_name, user.last_name))
        self.connection.commit()





        if update.message.text.lower() == "hello":
            if 5 <= current_hour < 12:
                await update.message.reply_text("Hi there,good morning✋")
            elif 12 <= current_time < 17:
                await update.message.reply_text("Hi there,good afternoon✋")
            elif 17 <= current_time < 20:
                await update.message.reply_text("Hi there,good evening✋")
            else:
                await update.message.reply_text("Hi there,good night✋")
        if update.message.text.lower() == "how are you?":
            await update.message.reply_text("Im fine,nice to meet you❣️")
        if update.message.text.lower() == "bye":
            await update.message.reply_text("have a good time,goodbye✋❤️")
        if update.message.text.lower() == "thanks":
            await update.message.reply_text("your welcome")
                            
    async def show_db(self,update:Update,context:ContextTypes.DEFAULT_TYPE):
         try:
             self.cursor.execute("SELECT user_id,username, first_name, last_name FROM bot ORDER BY id DESC LIMIT 5")
             rows = self.cursor.fetchall()
             if rows:
                 response = "\n".join([f"{u} ({f} {l})" for u, f, l  in rows])
                 await update.message.reply_text("Last_users:\n" + response)
             else:
                 await update.message.reply_text("No users sorted yet.")
         except sqlite3.Error as e:
             await update.message.reply_text(f"Database error: {e}")

    def close_db(self):
        if hasattr(self,'connection') and self.connection:
            self.connection.close()
        
        

    def run(self):
        """Run the bot"""
        print("Bot is starting")
        self.application.run_polling()
        print("Bot is running")
        self.close_db()
        

if __name__ == "__main__":
    Token = "8271405144:AAGXV9B6anu8oHG9eRd0AsmVocbwHcDCtA8"
    bot = TelegramBot(Token)
    bot.run()
        
    





