import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ Bot {bot.user} está online!')

@bot.event
async def on_member_join(member):
    role = member.guild.get_role(1514755909719425068)
    if role:
        await member.add_roles(role)
        print(f'✅ Cargo adicionado a {member.name}')

# ⭐ COLE SEU NOVO TOKEN AQUI (dentro das aspas) ⭐
bot.run('MTUxNDgwMTIzODk4MDY4OTk0MA.GzSynk.43uKxHrjnRIcZbpTKDAKIXbre1Bcc91cfrn3u8')