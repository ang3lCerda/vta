import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from process_data import get_rank, get_match_history


# Load variables from .env
load_dotenv()

# Read token from environment
TOKEN = os.getenv("DISCORD-TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("Hello! Frankie is Alex's boy toy lol")

@bot.command()
async def rank(ctx, *, user: str):
    try:
        rank, number = get_rank(user)
        await ctx.send(f"{user} is {rank} {number} RR")
    except Exception as e:
        await ctx.send(f"Error fetching rank: {e}")
@bot.command()
async def matches(ctx, *, user: str):
        number = get_match_history(user)
        await ctx.send(f"{user} has played {number}")

    
bot.run(TOKEN)
