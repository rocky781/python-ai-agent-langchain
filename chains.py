"""
Chain implementations for the AI agent
"""
from langchain.chains import LLMChain, SimpleSequentialChain
from langchain.agents import initialize_agent, AgentType
from main import get_llm
from tools import tools
from prompts import get_prompt
import os
from dotenv import load_dotenv

load_dotenv()

llm = get_llm("gpt")

def create_simple_chain(prompt_type: str = "general"):
    prompt = get_prompt(prompt_type)
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain

def create_math_chain():
    math_prompt = get_prompt("math")
    return LLMChain(llm=llm, prompt=math_prompt)

def create_code_chain():
    code_prompt = get_prompt("code")
    return LLMChain(llm=llm, prompt=code_prompt)

def create_research_chain():
    research_prompt = get_prompt("research")
    return LLMChain(llm=llm, prompt=research_prompt)

def create_sequential_chain(chain1, chain2):
    return SimpleSequentialChain(chains=[chain1, chain2], verbose=True)

def create_agent_chain(agent_type: str = "conversational"):
    if agent_type == "conversational":
        return initialize_agent(
            tools, 
            llm, 
            agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION, 
            verbose=True
        )
    else:
        return initialize_agent(
            tools, 
            llm, 
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
            verbose=True
        )

if __name__ == "__main__":
    chain = create_simple_chain("general")
    result = chain.run("What is 2 + 2?")
    print(f"Result: {result}")
