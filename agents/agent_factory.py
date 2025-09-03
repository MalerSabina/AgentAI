from typing import Dict, Any, Type
from .base_agent import BaseAgent
from .security_agent import SecurityAgent
from .network_agent import NetworkAgent
from .data_analysis_agent import DataAnalysisAgent
from .cloud_security_agent import CloudSecurityAgent
import logging

class AgentFactory:
    """Factory class for creating different types of agents"""
    
    # Registry of available agent types
    AGENT_REGISTRY = {
        'security': SecurityAgent,
        'network': NetworkAgent,
        'data_analysis': DataAnalysisAgent,
        'cloud_security': CloudSecurityAgent,
        # Add more agent types here
    }
    
    @classmethod
    def create_agent(cls, agent_type: str, config: Dict[str, Any]) -> BaseAgent:
        """
        Create and configure an agent based on type and configuration
        
        Args:
            agent_type: Type of agent to create
            config: Configuration dictionary for the agent
            
        Returns:
            Configured agent instance
            
        Raises:
            ValueError: If agent type is not supported
            KeyError: If required configuration is missing
        """
        try:
            # Validate agent type
            if agent_type not in cls.AGENT_REGISTRY:
                available_types = list(cls.AGENT_REGISTRY.keys())
                raise ValueError(
                    f"Unknown agent type: {agent_type}. "
                    f"Available types: {available_types}"
                )
            
            # Get agent class
            agent_class = cls.AGENT_REGISTRY[agent_type]
            
            # Validate required configuration
            cls._validate_config(agent_type, config)
            
            # Create agent instance
            agent = agent_class(agent_type, config)
            
            # Initialize agent-specific components
            cls._initialize_agent(agent, config)
            
            logging.info(f"Successfully created {agent_type} agent with ID: {agent.agent_id}")
            return agent
            
        except Exception as e:
            logging.error(f"Failed to create {agent_type} agent: {str(e)}")
            raise
    
    @classmethod
    def _validate_config(cls, agent_type: str, config: Dict[str, Any]):
        """Validate configuration for specific agent type"""
        required_fields = cls._get_required_fields(agent_type)
        
        for field in required_fields:
            if field not in config:
                raise KeyError(f"Missing required configuration field: {field}")
    
    @classmethod
    def _get_required_fields(cls, agent_type: str) -> list:
        """Get required configuration fields for agent type"""
        field_requirements = {
            'security': ['risk_threshold', 'monitoring_interval'],
            'network': ['network_range', 'protocols'],
            'data_analysis': ['data_sources', 'analysis_models'],
            'cloud_security': ['cloud_providers', 'security_standards', 'compliance_frameworks'],
        }
        return field_requirements.get(agent_type, [])
    
    @classmethod
    def _initialize_agent(cls, agent: BaseAgent, config: Dict[str, Any]):
        """Initialize agent-specific components after creation"""
        agent_type = agent.__class__.__name__.lower().replace('agent', '')
        
        if isinstance(agent, SecurityAgent):
            cls._initialize_security_agent(agent, config)
        elif isinstance(agent, NetworkAgent):
            cls._initialize_network_agent(agent, config)
        elif isinstance(agent, DataAnalysisAgent):
            cls._initialize_data_analysis_agent(agent, config)
        elif isinstance(agent, CloudSecurityAgent):
            cls._initialize_cloud_security_agent(agent, config)
    
    @classmethod
    def _initialize_security_agent(cls, agent: SecurityAgent, config: Dict[str, Any]):
        """Initialize security agent specific components"""
        # Load ML models
        if 'model_path' in config:
            agent._load_ml_model(config['model_path'])
        
        # Set up threat intelligence feeds
        if 'threat_feeds' in config:
            agent.setup_threat_feeds(config['threat_feeds'])
        
        # Configure alerting
        if 'alert_config' in config:
            agent.configure_alerting(config['alert_config'])
    
    @classmethod
    def _initialize_network_agent(cls, agent: NetworkAgent, config: Dict[str, Any]):
        """Initialize network agent specific components"""
        # Set up network monitoring
        if 'network_interfaces' in config:
            agent.setup_network_monitoring(config['network_interfaces'])
        
        # Configure packet capture
        if 'capture_config' in config:
            agent.configure_packet_capture(config['capture_config'])
    
    @classmethod
    def _initialize_data_analysis_agent(cls, agent: DataAnalysisAgent, config: Dict[str, Any]):
        """Initialize data analysis agent specific components"""
        # Set up data connections
        if 'data_sources' in config:
            agent.connect_data_sources(config['data_sources'])
        
        # Load analysis models
        if 'models' in config:
            agent.load_models(config['models'])
    
    @classmethod
    def _initialize_cloud_security_agent(cls, agent: CloudSecurityAgent, config: Dict[str, Any]):
        """Initialize cloud security agent specific components"""
        # Set up cloud provider connections
        if 'cloud_credentials' in config:
            agent.setup_cloud_connections(config['cloud_credentials'])
        
        # Configure compliance frameworks
        if 'compliance_config' in config:
            agent.configure_compliance_frameworks(config['compliance_config'])
        
        # Set up threat intelligence
        if 'threat_intelligence' in config:
            agent.setup_threat_intelligence(config['threat_intelligence'])

# Convenience function for backward compatibility
def create_agent(agent_type: str, config: Dict[str, Any]) -> BaseAgent:
    """Create an agent using the factory"""
    return AgentFactory.create_agent(agent_type, config)