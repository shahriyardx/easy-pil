# Discord bots

Bots often make images from user data: welcome cards, rank cards, profile cards. This page shows how to do that without blocking the bot.

The examples use [discord.py](https://discordpy.readthedocs.io). nextcord and other forks work the same way.

## A welcome card

```py
import io

import discord
from discord.ext import commands

from easy_pil import AsyncEditor, Canvas, Font, load_image_async

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_member_join(member: discord.Member) -> None:
    avatar = await load_image_async(member.display_avatar.url)

    card = AsyncEditor(Canvas((900, 300), color="#121211"))
    profile = AsyncEditor(avatar)
    await profile.resize((180, 180)).circle_image()

    await card.paste(profile.editor, (60, 60)).text(
        (280, 100), f"Welcome, {member.display_name}!",
        font=Font.poppins("bold", size=44), color="white",
    ).text(
        (280, 170), f"You are member #{member.guild.member_count}",
        font=Font.poppins(size=26), color="#a9a59c",
    )

    data = await card.to_bytes()
    channel = member.guild.system_channel
    if channel:
        file = discord.File(fp=io.BytesIO(data), filename="welcome.png")
        await channel.send(file=file)


bot.run("YOUR_TOKEN")
```

## Steps

1. Load the avatar with [`load_image_async`](/api/utils#load-image-async). It does not block the bot.
2. Build the card with [`AsyncEditor`](/guide/async). Each `await` runs in a thread.
3. Get PNG bytes with `await card.to_bytes()`.
4. Send them with `discord.File`.

## A slash command

```py
import io

import discord
from discord import app_commands

from easy_pil import AsyncEditor, Canvas, Font


@app_commands.command(name="level", description="Show your level card")
async def level(interaction: discord.Interaction) -> None:
    card = AsyncEditor(Canvas((600, 160), color="#121211"))
    await card.text((30, 30), interaction.user.display_name, font=Font.poppins("bold", size=36), color="white").rounded_bar(
        (30, 100), 540, 24, percentage=62, fill="white",
    )
    data = await card.to_bytes()
    await interaction.response.send_message(file=discord.File(io.BytesIO(data), "level.png"))
```

## Tips

- Load fonts once at the top of your file, not in every command.
- Keep cards small. A 900 × 300 PNG is usually under 200 KB.
- Use one `AsyncEditor` per command call. Do not share one between commands.
