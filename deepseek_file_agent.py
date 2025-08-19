from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.deepseek import DeepSeekProvider
from file_ops import list_files as fs_list_files, read_file as fs_read_file, rename_file as fs_rename_file
import os
from dotenv import load_dotenv

load_dotenv()
deepseek_api_key = os.getenv('DEEPSEEK_API_KEY')
print('api key = ' + deepseek_api_key)
if not deepseek_api_key:
    raise RuntimeError("Missing DEEPSEEK_API_KEY in environment or .env")

model = OpenAIModel(
    'deepseek-chat',
    provider=DeepSeekProvider(api_key=deepseek_api_key),
)

system_prompt = """
You are an experienced programmer.
You are given a task to manage files in a folder.
You can list files, read files, and rename files.
Only operate within the 'languages' directory.
"""

agent = Agent(model,
    system_prompt=system_prompt,
    tools=[fs_list_files, fs_read_file, fs_rename_file])

def main():
    history = []
    while True:
        user_input = input("Input: ")
        response = agent.run_sync(user_input, message_history=history)
        print(response)
        history = list(response.all_messages())
        print(history)
        print(response.output)

if __name__ == "__main__":
    main()