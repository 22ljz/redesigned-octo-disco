from datetime import datetime
import discord
import json
import os
import asyncio

config = json.loads(os.environ['CONFIG'])

client = discord.Client()


@client.event
async def on_ready():
    for guild in self.guilds:
        async for message in guild.search(
            authors=[self.user],
            before=datetime.now() - timedelta(days=7),
            limit=sys.maxsize,
        ):
            await message.delete()

    for friend in self.friends:
        async for message in friend.user.search(
            authors=[self.user],
            before=datetime.now() - timedelta(days=7),
            limit=sys.maxsize,
        ):
            await message.delete()

    game = discord.Activity(
        type=discord.ActivityType.playing,
        application_id=config['application_id'],
        name=config['name'],
        assets=config['assets'],
    )
    await client.change_presence(activity=game, status=discord.Status.online)
    await asyncio.sleep(4 * 60 * 60)
    await client.close()

if __name__ == "__main__":
    client.run(os.environ['TOKEN'], log_handler = None)
