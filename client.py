import truststore
truststore.inject_into_ssl()

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  
client = OpenAI()
