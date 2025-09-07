import os
import datetime
import asyncio
from telegram import Bot
from telegram.ext import Application
import pytz

# Sostituisci con il tuo token del bot
BOT_TOKEN = "os.getenv('BOT_TOKEN')
"

# ID del gruppo/canale dove mandare i messaggi
# Per ottenerlo: aggiungi il bot al gruppo e usa @userinfobot
CHAT_ID = "os.getenv('CHAT_ID')"  

# Fuso orario (modifica secondo le tue esigenze)
TIMEZONE = pytz.timezone('Europe/Rome')

async def calcola_giorni_natale():
    """Calcola i giorni rimanenti fino a Natale"""
    oggi = datetime.date.today()
    natale = datetime.date(oggi.year, 12, 25)
    
    # Se Natale è già passato, considera l'anno prossimo
    if oggi > natale:
        natale = datetime.date(oggi.year + 1, 12, 25)
    
    giorni_rimasti = (natale - oggi).days
    return giorni_rimasti

async def invia_countdown():
    """Invia il messaggio di countdown"""
    bot = Bot(token=BOT_TOKEN)
    
    giorni = await calcola_giorni_natale()
    
    if giorni == 0:
        messaggio = "🎄 È NATALE! Buon Natale a tutti! 🎅🎁"
    elif giorni == 1:
        messaggio = "🎄 Manca 1 giorno a Natale! 🎅"
    else:
        messaggio = f"🎄 Mancano {giorni} giorni a Natale 🎄"
    
    try:
        await bot.send_message(chat_id=CHAT_ID, text=messaggio)
        print(f"Messaggio inviato: {messaggio}")
    except Exception as e:
        print(f"Errore nell'invio: {e}")

async def scheduler():
    """Scheduler che esegue il task ogni giorno alle 10:00"""
    while True:
        ora_attuale = datetime.datetime.now(TIMEZONE)
        
        # Calcola il prossimo invio alle 10:00
        prossimo_invio = ora_attuale.replace(hour=10, minute=0, second=0, microsecond=0)
        
        # Se sono già passate le 10:00 oggi, programma per domani
        if ora_attuale >= prossimo_invio:
            prossimo_invio += datetime.timedelta(days=1)
        
        # Calcola i secondi di attesa
        attesa = (prossimo_invio - ora_attuale).total_seconds()
        
        print(f"Prossimo invio programmato per: {prossimo_invio}")
        
        # Aspetta fino al momento giusto
        await asyncio.sleep(attesa)
        
        # Invia il messaggio
        await invia_countdown()
        
        # Aspetta un po' per evitare loop immediati
        await asyncio.sleep(60)

async def main():
    """Funzione principale"""
    print("🎄 Bot Countdown Natale avviato!")
    print("Premere Ctrl+C per fermare il bot")
    
    # Testa subito l'invio
    print("Test invio messaggio...")
    await invia_countdown()
    
    # Avvia lo scheduler
    await scheduler()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot fermato!")
    except Exception as e:
        print(f"❌ Errore: {e}")
