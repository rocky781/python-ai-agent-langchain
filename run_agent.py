"""
Simple AI Agent with Tools
A Python AI agent built from scratch using LangChain.
"""
from main import get_llm, get_response
from tools import tools
from langchain.agents import initialize_agent, AgentType
import os
from dotenv import load_dotenv

load_dotenv()

def create_agent(model_name: str = "claude"):
    llm = get_llm(model_name)
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    return agent

def run_query(agent, query: str):
    response = agent.run(query)
    return response

if __name__ == "__main__":
    model = input("Choose model (claude/gpt): ").strip().lower()
    agent = create_agent(model)
    
    print("AI Agent ready! Type 'exit' to quit.")
    while True:
        query = input("\nYou: ")
        if query.lower() in ["exit", "quit"]:
            break
        try:
            response = run_query(agent, query)
            print(f"AI: {response}")
        except Exception as e:
            print(f"Error: {e}")
