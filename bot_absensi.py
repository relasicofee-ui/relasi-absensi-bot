from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import datetime
import pandas as pd
import os

TOKEN = "8877107414:AAGN7TqXmOjx2_ViPxo_0CBJvDa5bXz8BsA"

staff = {
    "aisyah": "KASIR",
    "akbar": "BARISTA",
    "apri": "WT",
    "bintang": "WT",
    "cindy": "KITCHEN",
    "dafa": "WT",
    "dika": "BARISTA",
    "feli": "WT",
    "putri": "KITCHEN",
    "raka": "KITCHEN",
    "rani": "KITCHEN",
    "rara": "KASIR",
    "rino": "KITCHEN",
    "ruben": "WT",
    "sisi": "WT",
    "tia": "KASIR",
    "widya": "BARISTA",
    "zaki": "BARISTA"
}

FILE_NAME = "absensi_relasi.xlsx"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "☕ RELASI COFFEE ABSENSI BOT\\n\\n/checkin nama\\n/checkout nama\\n/rekap"
    )

async def checkin(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if len(context.args) == 0:
        await update.message.reply_text("Contoh: /checkin aisyah")
        return

    nama = context.args[0].lower()

    if nama not in staff:
        await update.message.reply_text("Nama tidak ditemukan")
        return

    now = datetime.now()

    data = {
        "Tanggal": [now.strftime("%Y-%m-%d")],
        "Jam": [now.strftime("%H:%M:%S")],
        "Nama": [nama.upper()],
        "Posisi": [staff[nama]],
        "Status": ["CHECK IN"]
    }

    df = pd.DataFrame(data)

    if os.path.exists(FILE_NAME):
        old = pd.read_excel(FILE_NAME)
        df = pd.concat([old, df], ignore_index=True)

    df.to_excel(FILE_NAME, index=False)

    await update.message.reply_text(
        f"✅ {nama.upper()} berhasil check in"
    )

async def checkout(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if len(context.args) == 0:
        await update.message.reply_text("Contoh: /checkout aisyah")
        return

    nama = context.args[0].lower()

    if nama not in staff:
        await update.message.reply_text("Nama tidak ditemukan")
        return

    now = datetime.now()

    data = {
        "Tanggal": [now.strftime("%Y-%m-%d")],
        "Jam": [now.strftime("%H:%M:%S")],
        "Nama": [nama.upper()],
        "Posisi": [staff[nama]],
        "Status": ["CHECK OUT"]
    }

    df = pd.DataFrame(data)

    if os.path.exists(FILE_NAME):
        old = pd.read_excel(FILE_NAME)
        df = pd.concat([old, df], ignore_index=True)

    df.to_excel(FILE_NAME, index=False)

    await update.message.reply_text(
        f"☕ {nama.upper()} berhasil check out"
    )

async def rekap(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not os.path.exists(FILE_NAME):
        await update.message.reply_text("Belum ada data")
        return

    await update.message.reply_document(document=open(FILE_NAME, "rb"))

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("checkin", checkin))
app.add_handler(CommandHandler("checkout", checkout))
app.add_handler(CommandHandler("rekap", rekap))

print("BOT RELASI AKTIF...")

app.run_polling()
