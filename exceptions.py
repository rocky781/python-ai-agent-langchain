"""
Exception classes for the AI agent
"""

class AgentError(Exception):
    """Base exception for agent errors"""
    pass

class APIKeyError(AgentError):
    """Raised when API key is missing"""
    pass

class LLMError(AgentError):
    """Raised when LLM call fails"""
    pass

class ToolError(AgentError):
    """Raised when tool execution fails"""
    pass

class ConfigurationError(AgentError):
    """Raised when configuration is invalid"""
    pass

class MemoryError(AgentError):
    """Raised when memory operation fails"""
    pass

class ParserError(AgentError):
    """Raised when output parsing fails"""
    pass

class TimeoutError(AgentError):
    """Raised when operation times out"""
    pass

def handle_agent_error(error: Exception) -> str:
    """Handle agent errors gracefully"""
    if isinstance(error, APIKeyError):
        return "Error: API key not configured. Please set your API key in .env"
    elif isinstance(error, LLMError):
        return f"Error: Failed to get response from LLM: {str(error)}"
    elif isinstance(error, ToolError):
        return f"Error: Tool execution failed: {str(error)}"
    elif isinstance(error, ConfigurationError):
        return f"Error: Invalid configuration: {str(error)}"
    elif isinstance(error, MemoryError):
        return f"Error: Memory operation failed: {str(error)}"
    elif isinstance(error, ParserError):
        return f"Error: Failed to parse response: {str(error)}"
    elif isinstance(error, TimeoutError):
        return f"Error: Operation timed out: {str(error)}"
    else:
        return f"Error: {str(error)}"
