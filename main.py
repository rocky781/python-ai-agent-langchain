from pydantic import BaseModel, Field
from typing import Union
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()


class ResponseModel(BaseModel):
    action: str = Field(description="The action that should be taken")
    action_input: str = Field(description="The input to the action")


def get_llm(model_name: str = "claude"):
    if model_name == "claude":
        return ChatAnthropic(
            model="claude-3-haiku-20240307",
            anthropic_api_key=os.environ.get("ANTHROPIC_API_KEY"),
            temperature=0
        )
    elif model_name == "gpt":
        return ChatOpenAI(
            model="gpt-3.5-turbo",
            openai_api_key=os.environ.get("OPENAI_API_KEY"),
            temperature=0
        )
    else:
        raise ValueError("Invalid model name. Use 'claude' or 'gpt'")


def get_response(cli: Union[ChatAnthropic, ChatOpenAI], prompt: str):
    ai_msg = cli.invoke(prompt)
    return ai_msg.content
