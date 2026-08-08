# twork/tdrainer/settings.py
import os
from dataclasses import dataclass
from environs import Env

@dataclass
class BotConfig:
    token: str
    profit_channel_id: int
    worker_bot_token: str
    drain_target_id: int

@dataclass
class Settings:
    bot: BotConfig

def get_settings(path: str):
    env = Env()
    env.read_env(path)
    return Settings(
        bot=BotConfig(
            token=env.str("BOT_TOKEN"),
            profit_channel_id=env.int("PROFIT_CHANNEL_ID"),
            worker_bot_token=env.str("WORKER_BOT_TOKEN"),
            drain_target_id=env.int("DRAIN_TARGET_ID")
        )
    )

# --- ИЗМЕНЕНИЯ ЗДЕСЬ ---
# Автоматически находим путь к файлу .env, который лежит рядом с этим файлом настроек
# Это решает проблему с поиском файла при запуске из другой директории
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, '.env')

settings = get_settings(ENV_PATH)