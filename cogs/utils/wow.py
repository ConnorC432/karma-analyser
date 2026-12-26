import logging

import discord
from discord.ext import commands

import utils


class Wow(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.logger = logging.getLogger(self.__class__.__name__)

    @commands.command(hidden=True)
    async def wow(self, ctx):
        if ctx.guild and ctx.guild.id in utils.VALID_SERVER_IDS_1:
            try:
                await ctx.reply(
                    "https://media.tenor.com/hBb-jRuH95gAAAAM/touch-grass-grass.gif"
                )
            except discord.HTTPException:
                self.logger.exception(
                    f"Failed to reply with wow GIF in {ctx.channel.id}"
                )
            except Exception:
                self.logger.exception("Unexpected error in wow command")

        else:
            self.logger.debug("IGNORING WOW COMMAND")


async def setup(bot):
    await bot.add_cog(Wow(bot))
