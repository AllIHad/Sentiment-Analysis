from dotenv import load_dotenv
import os

load_dotenv()

TWELVEDATA_API_KEY = os.getenv(
    "TWELVEDATA_API_KEY"
)

if not TWELVEDATA_API_KEY:

    raise ValueError(
        "TWELVEDATA_API_KEY tidak ditemukan di file .env"
    )