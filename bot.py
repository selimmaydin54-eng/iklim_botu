import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık!')

@bot.command()
async def merhaba(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh: int = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def yardim(ctx):
    await ctx.send(
        "Merhaba! Kullanabileceğin komutlar:\n"
        "`$merhaba`, `$naber`, `$iyiyim`, `$canim_sikildi`, "
        "`$bana_film_onerir_misin`, `$mem`, `$mem1` - `$mem7`, `$duck` ve `$fikir`"
    )

@bot.command()
async def naber(ctx):
    await ctx.send("İyiyim, teşekkür ederim! Sen nasılsın?")

@bot.command()
async def iyiyim(ctx):
    await ctx.send("Peki. Sana nasıl yardım edebilirim?")

@bot.command()
async def canim_sikildi(ctx):
    await ctx.send(
        "Tamam! O zaman sana birkaç oyun sitesi linki:\n"
        "<https://yandex.com.tr/games/>\n"
        "<https://poki.com>\n"
        "<https://roblox.com> (VPN gerekebilir!)"
    )

@bot.command()
async def bana_film_onerir_misin(ctx):
    await ctx.send("""Tabii! İşte birkaç film önerisi:
- Marvel's Avengers: Doomsday (2026)
- Interstellar (2014)
- Avatar: The Way of Water (2022)
- Spider-Man: Brand New Day (2026)
- Siyah Giyen Adamlar (2012)
- The Avengers (2012)
Rica ederim ;)""")

# Rastgele meme gönderen ana komut ($mem)
@bot.command()
async def mem(ctx):
    if not os.path.exists('images') or not os.listdir('images'):
        await ctx.send("Hata: `images` klasörü bulunamadı veya içi boş!")
        return
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        await ctx.send(file=discord.File(f))

# Belirli bir meme'i gönderen komutlar ($mem1 - $mem7)
async def send_specific_mem(ctx, filename):
    path = f'images/{filename}'
    if not os.path.exists(path):
        await ctx.send(f"Hata: `{path}` dosyası bulunamadı!")
        return
    with open(path, 'rb') as f:
        await ctx.send(file=discord.File(f))

@bot.command()
async def mem1(ctx):
    await send_specific_mem(ctx, 'mem1.png')

@bot.command()
async def mem2(ctx):
    await send_specific_mem(ctx, 'mem2.png')

@bot.command()
async def mem3(ctx):
    await send_specific_mem(ctx, 'mem3.png')

@bot.command()
async def mem4(ctx):
    await send_specific_mem(ctx, 'mem4.png')

@bot.command()
async def mem5(ctx):
    await send_specific_mem(ctx, 'mem5.png')

@bot.command()
async def mem6(ctx):
    await send_specific_mem(ctx, 'mem6.png')

@bot.command()
async def mem7(ctx):
    await send_specific_mem(ctx, 'mem7.png')

# Gerçek JSON döndüren API uç noktası düzeltildi
def get_duck_image_url():
    url = 'https://random-d.uk/api/random' # Doğru API adresi budur
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

el_isi_fikirleri = [
    "🥤 Plastik şişelerden saksı yapabilirsin!",
    "🖍️ Plastik kapaklarla renkli mozaik tablolar oluşturabilirsin!",
    "🌸 Plastik şişelerden dekoratif çiçekler yapabilirsin!",
    "🐦 Plastik şişelerden kuş yemliği tasarlayabilirsin!",
    "✏️ Plastik şişelerin alt kısımlarından kalemlik yapabilirsin!",
    "💡 Plastik ambalajları kullanarak dekoratif süsler hazırlayabilirsin!",
    "🕯️ Plastik şişeleri yarıdan kesip mumluk olarak kullanabilirsin!",
    "🧽 Plastik şişeleri squishy olarak kullanabilirsin(ama içilmemiş su şişesi olmalı)!"
]


@bot.command()
async def fikir(ctx):
    fikir = random.choice(el_isi_fikirleri)
    await ctx.send(
        f"🎨 **Bugünün geri dönüşüm projesi:**\n\n{fikir}\n\n"
        "Atıkları değerlendir, doğayı koru! 🌍"
