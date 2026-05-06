import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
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

chat_history =[]
while True:
    user_input=input("You: ").strip()

    if not user_input:
        continue

    if user_input.lower()=="quit":
        print("88")
        break

    user_msg = HumanMessage(content=user_input)

    context_messages = [*chat_history, user_msg]

    ai_message = ""
    for chunk in llm.stream(context_messages):
        print(chunk.content,end="",flush=True)
        ai_message += chunk.content
    print("\n")
    
    ai_message = AIMessage(content=ai_message)
    chat_history.append(user_msg)
    chat_history.append(ai_message)

#show chat history
#print("\nChat History:")
#for message in chat_history:
#print(f"{message.type}: {message.content}")

if __name__ == "__main__":
    main()
