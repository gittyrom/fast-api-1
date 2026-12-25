import truststore
truststore.inject_into_ssl()
from dotenv import load_dotenv 
from openai import OpenAI  
load_dotenv()  
client = OpenAI()  
response = client.responses.create( model="gpt-6-luna", input="Explain what a loop is in one sentence." )  
print(response.output_text)