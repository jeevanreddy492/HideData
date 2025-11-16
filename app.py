# app.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

secret_data = os.environ.get("MY_SECRET")

if secret_data is not None:
    print(f"Secret data: {secret_data}")
else:
    print("Secret not found in environment variables.")