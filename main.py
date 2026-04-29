import os
os.getenv("OPENAI_API_KEY")
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
os.getenv("OPENAI_API_KEY")

#llm model
llm = ChatOpenAI(
    
    model_name="gpt-3.5",
    temperature=0.7,
)

#main function
def main():
    api_key=os.getenv("OPENAI_API_KEY")
    print(api_key)
    agent_name="fahhhhhh"
    welcome_message=f'Hello from {agent_name} '
    print(welcome_message)

if __name__ == "__main__":
    load_dotenv()
    api_key=os.getenv("OPENAI_API_KEY")
    if api_key:
        print("API Key loaded successfully")
    else:
        print("API Key not found")
    













if __name__ == "__main__":
    main()
