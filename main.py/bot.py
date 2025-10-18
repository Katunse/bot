from config import TOKEN
from log import *


if __name__ == "__main__":
    print("Робит")
    bot_logic = BotLogic(TOKEN)
    bot_logic.start()
    print("Бот запущен!")
    bot_logic.bot.polling(non_stop=True)

