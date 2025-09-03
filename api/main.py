# from agents.agent_factory import create_agent
# from config.agent_config import AgentConfig
# import logging

# def main():
#     # Load configuration
#     config_manager = AgentConfig("config/agent_config.yaml")
    
#     try:
#         # Create different types of agents
#         security_agent = create_agent("security", config_manager.get_agent_config("security"))
#         network_agent = create_agent("network", config_manager.get_agent_config("network"))
#         data_agent = create_agent("data_analysis", config_manager.get_agent_config("data_analysis"))
        
#         # Use agents
#         security_agent.run_cycle({"event": "user_login", "user_id": "admin"})
#         network_agent.run_cycle({"packet": "network_packet_data"})
#         data_agent.run_cycle({"data": "analysis_data"})
        
#     except Exception as e:
#         logging.error(f"Failed to create or use agents: {str(e)}")

# if __name__ == "__main__":
#     main()

from fastapi import FastAPI
from .routes.agent_routes import router as agent_router

app = FastAPI(title="AI Agent API", version="1.0.0")

# Include routers
app.include_router(agent_router)

@app.get("/")
async def root():
    return {"message": "AI Agent API is running"}