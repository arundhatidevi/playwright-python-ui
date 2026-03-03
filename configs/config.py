import os
from configs.environments import Env

ENV = os.getenv("ENV", "DEV")

BASE_URL = {
    "DEV": Env.DEV,
    # "STAGE": Env.STAGE,
    # "PROD": Env.PROD
}[ENV]

HEADLESS = False
TIMEOUT = 30000
