"""
Prompt templates for the AI agent
"""
from langchain.prompts import PromptTemplate

math_helper_template = """You are a math helper. Use the calculator tool to solve math problems.
Question: {question}
Answer:"""

math_prompt = PromptTemplate(
    template=math_helper_template,
    input_variables=["question"]
)

general_helper_template = """You are a helpful AI assistant.
Use your available tools to answer questions accurately.
If you don't have a tool to answer, provide your best knowledge.

Question: {question}
Answer:"""

general_prompt = PromptTemplate(
    template=general_helper_template,
    input_variables=["question"]
)

code_helper_template = """You are a coding assistant.
Help the user with their programming questions.

Question: {question}
Answer:"""

code_prompt = PromptTemplate(
    template=code_helper_template,
    input_variables=["question"]
)

research_helper_template = """You are a research assistant.
Use available tools to search for information.

Question: {question}
Answer:"""

research_prompt = PromptTemplate(
    template=research_helper_template,
    input_variables=["question"]
)

prompts = {
    "math": math_prompt,
    "general": general_prompt,
    "code": code_prompt,
    "research": research_prompt
}

def get_prompt(prompt_type: str = "general"):
    return prompts.get(prompt_type, prompts["general"])
