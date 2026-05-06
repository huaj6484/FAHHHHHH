import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
load_dotenv(".env")
print("LLM API Key:",os.getenv("OPENAI_API_KEY"))
#llm model
llm = ChatOpenAI(
	model=os.getenv("OPENAI_API_MODEL", "gemma4:26b"),
	base_url=os.getenv("OPENAI_API_BASE", "http://203.71.78.31:8000/v1"),
	api_key=os.getenv("OPENAI_API_KEY", "sk-12345678"),
	temperature=0.0,
)

#main function
def main():
    agent_name="fahhhhhh"
    welcome_message=f'Hello from {agent_name} '
    print(welcome_message)
    print(llm.invoke("Hello, how are you?"))
    
#check api key
if __name__ == "__main__":
    load_dotenv()
    api_key=os.getenv("OPENAI_API_KEY")
    if api_key:
        print("API Key loaded successfully")
    else:
        print("API Key not found")

    llm = ChatOpenAI(
	model=os.getenv("OPENAI_API_MODEL", "gemma4:26b"),
	base_url=os.getenv("OPENAI_API_BASE", "http://203.71.78.31:8000/v1"),
	api_key=os.getenv("OPENAI_API_KEY", "sk-12345678"),
	temperature=0.7,
)

while True:
    user_input=input("You: ")
    if user_input=="\n" or user_input==" ":continue
    if user_input=="GET OUT":break
    response=llm.invoke(user_input)
    print("AI:",response.content)



if __name__ == "__main__":
    main()
