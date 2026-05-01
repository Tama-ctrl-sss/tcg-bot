import discord
from discord.ext import commands

import utils
import sheets

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
# READY EVENT
@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")

# ---------------- ADD SALE ----------------
@bot.command()
async def add(ctx, name, series, price, condition, date, *, notes=""):

    name = utils.normalize_name(name)
    grade = utils.detect_grade(notes)

    link = ""  # default empty if not provided

    if sheets.exists_duplicate(name, price, date):
        await ctx.send("⚠️ Duplicate entry detected")
        return

    sheets.add_row([
        date,
        name,
        series,
        price,
        condition,
        grade,
        link,
        str(ctx.author),
        notes
    ])

    await ctx.send(f"✅ Added: {name} | {price} | {grade}")

# ---------------- RECENT SALES ----------------
@bot.command()
async def recent(ctx, *, query):
    query = utils.normalize_name(query)

    data = sheets.get_all()
    results = utils.smart_search(query, data)

    if not results:
        await ctx.send("❌ No results found")
        return

    latest = results[-3:]

    msg = "📊 **Recent Sales**\n\n"

    for r in latest:
        name = r.get("Name", "Unknown")
        series = r.get("Series", "N/A")
        price = r.get("Price", "0")
        condition = r.get("Condition", "N/A")
        grade = r.get("Grade", "N/A")
        link = r.get("Link", "No link")
        date = r.get("Date", "N/A")

        msg += (
            f"🃏 {name}\n"
            f"📦 Series: {series}\n"
            f"💰 Price: {price}\n"
            f"⭐ Condition: {condition}\n"
            f"📊 Grade: {grade}\n"
            f"🔗 Link: {link}\n"
            f"📅 Date: {date}\n"
            f"----------------------\n"
        )

    await ctx.send(msg)
   

# ---------------- PRICE STATS ----------------
@bot.command()
async def price(ctx, *, query):
    query = normalize_name(query)

    data = get_all()
    results = smart_search(query, data)

    stats = price_stats(results)

    if not stats:
        await ctx.send("No data ❌")
        return

    await ctx.send(
        f"📊 {query}\n"
        f"Avg: {stats['avg']:.2f}\n"
        f"High: {stats['high']}\n"
        f"Low: {stats['low']}"
    )


# ---------------- TREND ----------------
@bot.command()
async def trend(ctx, *, query):
    query = normalize_name(query)

    data = get_all()
    results = [r for r in data if query.lower() in r["Series"].lower()]

    prices = [float(r["Price"]) for r in results[-10:]]

    if len(prices) < 2:
        await ctx.send("Not enough data 📉")
        return

    trend = "UP 📈" if prices[-1] > prices[0] else "DOWN 📉"

    await ctx.send(f"{query} trend: {trend}")


# ---------------- HELP ----------------
@bot.command()
async def tcghelp(ctx):
    await ctx.send("""
🧠 TCG BOT COMMANDS:

!add name series price condition date notes
!recent name
!price name
!trend series

Example:
!add luffy OP08 250 NM 2026-04-30 PSA 10 ebay sale
""")

import os
bot.run(os.getenv("MTQ5OTIxOTY5MTgxNjg4MjE4Ng.GNO1qk.kjWxDkHUN--FWVPOKubPZiInERgt5QQDSnefW8"))
