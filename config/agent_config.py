import yaml
from typing import Dict, Any
from pathlib import Path


class AgentConfig:
    def __init__(self, config_path: str):
        self.config_path = Path(config_path)
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        with open(self.config_path, 'r') as file:
            return yaml.safe_load(file)
    
    def get_agent_config(self, agent_type: str) -> Dict[str, Any]:
        """Get configuration for a specific agent type"""
        if agent_type not in self.config:
            raise ValueError(f"Agent type '{agent_type}' not found in config")
        return self.config[agent_type]
    
    def get_all_configs(self) -> Dict[str, Any]:
        """Get all agent configurations"""
        return self.config
