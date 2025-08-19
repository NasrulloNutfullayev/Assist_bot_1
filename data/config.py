import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('TOKEN')
ADMINS = [int(i)  for i in str(os.getenv('ADMINS')).split(',')]
