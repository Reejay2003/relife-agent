"""
Base Tool Class
All tools inherit from this class
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List


class BaseTool(ABC):
    """
    Abstract base class for all tools
    """
    
    def execute(self, action: str, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a tool action with given arguments
        """
        if not hasattr(self, action):
            raise ValueError(f"Action '{action}' not supported by {self.__class__.__name__}")
        
        method = getattr(self, action)
        return method(**args)
    
    @abstractmethod
    def get_available_actions(self) -> List[str]:
        """
        Return list of available actions for this tool
        """
        pass