"""
Callbacks for agent operations
"""
from typing import Any, Dict, Callable
from datetime import datetime

class AgentCallbacks:
    def __init__(self):
        self.on_start = None
        self.on_end = None
        self.on_error = None
        self.on_tool_start = None
        self.on_tool_end = None
    
    def set_on_start(self, callback: Callable):
        self.on_start = callback
    
    def set_on_end(self, callback: Callable):
        self.on_end = callback
    
    def set_on_error(self, callback: Callable):
        self.on_error = callback
    
    def set_on_tool_start(self, callback: Callable):
        self.on_tool_start = callback
    
    def set_on_tool_end(self, callback: Callable):
        self.on_tool_end = callback
    
    def trigger_start(self, query: str):
        if self.on_start:
            self.on_start(query)
    
    def trigger_end(self, response: str):
        if self.on_end:
            self.on_end(response)
    
    def trigger_error(self, error: Exception):
        if self.on_error:
            self.on_error(error)
    
    def trigger_tool_start(self, tool_name: str, tool_input: Any):
        if self.on_tool_start:
            self.on_tool_start(tool_name, tool_input)
    
    def trigger_tool_end(self, tool_name: str, tool_output: Any):
        if self.on_tool_end:
            self.on_tool_end(tool_name, tool_output)

def log_callback(query: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Started processing query: {query}")

def log_response(response: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Generated response: {response[:100]}...")

def log_error(error: Exception):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Error occurred: {str(error)}")

callbacks = AgentCallbacks()
callbacks.set_on_start(log_callback)
callbacks.set_on_end(log_response)
callbacks.set_on_error(log_error)
