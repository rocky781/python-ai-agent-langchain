"""
CLI interface for the AI agent
"""
import sys
from main import get_llm, get_response
from agent import run_agent
from agent_memory import chat_with_memory
from config import config

def print_welcome():
    print("=" * 50)
    print("AI Agent CLI")
    print("=" * 50)
    print("Commands:")
    print("  simple - Simple chat without tools")
    print("  agent  - Chat with tools")
    print("  memory - Chat with memory")
    print("  config - Show configuration")
    print("  exit   - Exit the program")
    print("=" * 50)

def run_simple_mode():
    print("\nSimple Mode - Type 'back' to return to menu")
    model = input("Choose model (claude/gpt): ").strip().lower()
    llm = get_llm(model)
    
    while True:
        query = input("\nYou: ")
        if query.lower() == "back":
            break
        response = get_response(llm, query)
        print(f"AI: {response}")

def run_agent_mode():
    print("\nAgent Mode - Type 'back' to return to menu")
    while True:
        query = input("\nYou: ")
        if query.lower() == "back":
            break
        try:
            response = run_agent(query)
            print(f"AI: {response}")
        except Exception as e:
            print(f"Error: {e}")

def run_memory_mode():
    print("\nMemory Mode - Type 'back' to return to menu")
    while True:
        query = input("\nYou: ")
        if query.lower() == "back":
            break
        try:
            response = chat_with_memory(query)
            print(f"AI: {response}")
        except Exception as e:
            print(f"Error: {e}")

def show_config():
    print("\nCurrent Configuration:")
    print(f"  Default Model: {config.DEFAULT_MODEL}")
    print(f"  Temperature: {config.TEMPERATURE}")
    print(f"  Max Tokens: {config.MAX_TOKENS}")
    print(f"  Verbose: {config.VERBOSE}")

def main():
    print_welcome()
    
    while True:
        choice = input("\nEnter command: ").strip().lower()
        
        if choice == "simple":
            run_simple_mode()
        elif choice == "agent":
            run_agent_mode()
        elif choice == "memory":
            run_memory_mode()
        elif choice == "config":
            show_config()
        elif choice in ["exit", "quit"]:
            print("Goodbye!")
            break
        else:
            print("Invalid command. Try again.")

if __name__ == "__main__":
    main()
