import os
os.getenv("OPENAI_API_KEY")
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
os.getenv("OPENAI_API_KEY")


#llm model
llm = ChatOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    model_name="gpt-3.5",
    temperature=0.7,
)

#main function
def main():
    agent_name="fahhhhhh"
    welcome_message=f'Hello from {agent_name}!'
    print(welcome_message)















if __name__ == "__main__":
    main()
