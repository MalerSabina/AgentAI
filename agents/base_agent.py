from abc import ABC, abstractmethod
from typing import Dict, Any, List
import logging

class BaseAgent(ABC):
    def __init__(self, agent_id: str, config: Dict[str, Any]):
        self.agent_id = agent_id
        self.config = config
        self.logger = logging.getLogger(f"Agent_{agent_id}")
        self.memory = {}  # Simple in-memory storage
        
    @abstractmethod
    def perceive(self, input_data: Any) -> Dict[str, Any]:
        """Process input data and extract relevant information"""
        pass
    
    @abstractmethod
    def think(self, perception: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze perception and decide on action"""
        pass
    
    @abstractmethod
    def act(self, decision: Dict[str, Any]) -> Any:
        """Execute the decided action"""
        pass
    
    def run_cycle(self, input_data: Any) -> Any:
        """Main agent loop: perceive -> think -> act"""
        perception = self.perceive(input_data)
        decision = self.think(perception)
        result = self.act(decision)
        return result