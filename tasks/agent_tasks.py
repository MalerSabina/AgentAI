from .celery_app import celery_app
from agents.agent_factory import create_agent
from config.agent_config import AgentConfig
import logging

@celery_app.task(bind=True)
def process_agent_task(self, agent_type: str, input_data: dict):
    """Process agent task asynchronously"""
    try:
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'current': 0, 'total': 100, 'status': 'Initializing agent...'}
        )
        
        # Load configuration
        config_manager = AgentConfig("config/agent_config.yaml")
        agent_config = config_manager.get_agent_config(agent_type)
        
        # Create agent
        agent = create_agent(agent_type, agent_config)
        
        # Update progress
        self.update_state(
            state='PROGRESS',
            meta={'current': 25, 'total': 100, 'status': 'Agent created, processing...'}
        )
        
        # Process request
        result = agent.run_cycle(input_data)
        
        # Update progress
        self.update_state(
            state='PROGRESS',
            meta={'current': 75, 'total': 100, 'status': 'Processing complete, finalizing...'}
        )
        
        # Return result
        return {
            'status': 'SUCCESS',
            'result': result,
            'confidence': 0.9,
            'reasoning': 'Processed successfully'
        }
        
    except Exception as e:
        logging.error(f"Task failed: {str(e)}")
        # Update task state to failed
        self.update_state(
            state='FAILURE',
            meta={'error': str(e)}
        )
        raise

@celery_app.task
def batch_process_agents(agent_type: str, input_data_list: list):
    """Process multiple agent tasks in batch"""
    results = []
    for i, input_data in enumerate(input_data_list):
        try:
            result = celery_app.send_task('process_agent_task', args=[agent_type, input_data])
            results.append({
                'index': i,
                'task_id': result.id,
                'status': 'queued'
            })
        except Exception as e:
            results.append({
                'index': i,
                'error': str(e),
                'status': 'failed'
            })
    
    return results