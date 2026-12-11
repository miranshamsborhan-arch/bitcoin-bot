import getpass
import telebot
import requests

token=getpass.getpass("bot token:")
bot=telebot.TeleBot(token)
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message,' سلام !برای دریافت  قیمت/btcرا بزن.')

@bot.message_handler(commands=['btc'])
def bitcoin(message):

    try:
        url="https://api.coingecko.com/api/v3/simple/price"
        params={
            "ids":"bitcoin",
            "vs_currencies":"usd",
            "include_24hr_change":"true",


        }
        response=requests.get(url,params=params,timeout=30)
        response.raise_for_status()
        data=response.json()
        price=data["bitcoin"]["usd"]
        print(data["bitcoin"])
        change=data["bitcoin"]["usd_24h_change"]
        
        text=(
            f"₿ Bitcoin\n"
            f"Price:${price:,.2f}\n"
            f"24h Change:{change:.2f}%")
        bot.reply_to(message,text)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("ERROR:",repr(e))
        bot.reply_to(message,"خطا در دریافت قیمت .دوباره تلاش کن")

print("Bot is running!")
bot.infinity_polling(skip_pending=True,none_stop=True)

  


