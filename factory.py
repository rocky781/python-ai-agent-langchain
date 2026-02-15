"""
Agent factory for creating different types of agents
"""
from typing import Optional
from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from main import get_llm
from tools import tools
import os
from dotenv import load_dotload

load_dotenv()

class AgentFactory:
    @staticmethod
    def create_simple_agent():
        """Create a simple agent without memory"""
        llm = get_llm("gpt")
        return initialize_agent(
            tools,
            llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
    
    @staticmethod
    def create_conversational_agent():
        """Create an agent with conversation memory"""
        llm = get_llm("gpt")
        memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        return initialize_agent(
            tools,
            llm,
            agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
            memory=memory,
            verbose=True
        )
    
    @staticmethod
    def create_structured_agent():
        """Create an agent for structured outputs"""
        llm = get_llm("gpt")
        return initialize_agent(
            tools,
            llm,
            agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
    
    @staticmethod
    def create_custom_agent(agent_type: str = "conversational"):
        """Create a custom agent based on type"""
        agents = {
            "simple": AgentFactory.create_simple_agent,
            "conversational": AgentFactory.create_conversational_agent,
            "structured": AgentFactory.create_structured_agent
        }
        return agents.get(agent_type, AgentFactory.create_simple_agent)()

def get_agent(agent_type: str = "conversational"):
    return AgentFactory.create_custom_agent(agent_type)
