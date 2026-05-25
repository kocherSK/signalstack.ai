import os
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("MODEL")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
