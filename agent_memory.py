"""
Agent with memory and conversation history
"""
from langchain.memory import ConversationBufferMemory
from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from langchain.prompts import MessagesPlaceholder
from tools import tools
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=os.environ.get("OPENAI_API_KEY"), temperature=0)

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory,
    verbose=True,
    prompt="""You are a helpful AI assistant. Use the available tools to help the user.
    Remember the conversation history and use it to provide better responses."""
)

def chat_with_memory(user_input: str) -> str:
    response = agent.run(input=user_input)
    return response

if __name__ == "__main__":
    print("Chat with AI Agent (with memory)!")
    print("Type 'exit' to quit.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        try:
            response = chat_with_memory(user_input)
            print(f"AI: {response}\n")
        except Exception as e:
            print(f"Error: {e}\n")
