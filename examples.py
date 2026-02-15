"""
Examples for using the AI agent
"""
from main import get_llm, get_response
from agent import run_agent
from agent_memory import chat_with_memory

def example_basic_chat():
    """Basic chat example"""
    llm = get_llm("gpt")
    response = get_response(llm, "Hello! How are you?")
    print(f"Response: {response}")

def example_with_tools():
    """Using tools with agent"""
    response = run_agent("What is 25 + 17?")
    print(f"Response: {response}")

def example_math_problem():
    """Solving math problems"""
    response = run_agent("If I have 5 apples and I buy 10 more, then eat 3, how many do I have?")
    print(f"Response: {response}")

def example_with_memory():
    """Using memory for conversation"""
    chat_with_memory("My name is John")
    chat_with_memory("What's my name?")
    chat_with_memory("What's the weather today?")

def example_time_query():
    """Query current time"""
    response = run_agent("What time is it?")
    print(f"Response: {response}")

def example_search():
    """Search example"""
    response = run_agent("Who is Albert Einstein?")
    print(f"Response: {response}")

if __name__ == "__main__":
    print("Running examples...")
    example_basic_chat()
    print("\n" + "="*50 + "\n")
    example_with_tools()
    print("\n" + "="*50 + "\n")
    example_time_query()
