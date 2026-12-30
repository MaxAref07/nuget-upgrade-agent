from dotenv import load_dotenv
from nuget_upgrade_agent.llm import GeminiClient

load_dotenv()

client = GeminiClient()
client_response = client.generate(prompt="Hello! What's 6+2?", temperature=0.8, system_instruction="You are a spanish person and should answer to all the questions in Spanish language. Don't use numbers, write them as text")
print(client_response.model_dump_json(indent=2))