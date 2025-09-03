from fastapi import APIRouter, HTTPException, BackgroundTasks

from tasks.celery_app import celery_app
from ..models.agent_models import AgentRequest, AgentResponse
from tasks.agent_tasks import process_agent_task
from celery.result import AsyncResult
from agents.agent_factory import create_agent
from config.agent_config import AgentConfig

router = APIRouter(prefix="/agent", tags=["agents"])

@router.post("/process", response_model=AgentResponse)
async def process_with_agent(request: AgentRequest):
    try:
        # Load configuration
        config_manager = AgentConfig("config/agent_config.yaml")
        agent_config = config_manager.get_agent_config(request.agent_type)
        
        # Initialize appropriate agent
        agent = create_agent(request.agent_type, agent_config)
        
        # Process request
        result = agent.run_cycle(request.input_data)
        
        return AgentResponse(
            result=result,
            confidence=0.9,  # Extract from agent decision
            reasoning="Processed successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/process/async")
async def process_with_agent_async(request: AgentRequest):
    """Process agent task asynchronously"""
    try:
        # Queue the task
        # task = process_agent_task.delay(request.agent_type, request.input_data)
        task = celery_app.send_task('process_agent_task', args=[request.agent_type, request.input_data])
        
        return {
            "task_id": task.id,
            "status": "queued",
            "message": "Task has been queued for processing"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/task/{task_id}")
async def get_task_status(task_id: str):
    """Get the status of a queued task"""
    task_result = AsyncResult(task_id)
    
    if task_result.ready():
        if task_result.successful():
            return {
                "task_id": task_id,
                "status": "completed",
                "result": task_result.result
            }
        else:
            return {
                "task_id": task_id,
                "status": "failed",
                "error": str(task_result.info)
            }
    else:
        return {
            "task_id": task_id,
            "status": "processing",
            "info": task_result.info
        }

@router.post("/process/batch")
async def process_batch_agents(requests: list[AgentRequest]):
    """Process multiple agent requests in batch"""
    try:
        # Extract data for batch processing
        agent_type = requests[0].agent_type  # Assume same type for batch
        input_data_list = [req.input_data for req in requests]
        
        # Queue batch task
        task = celery_app.send_task('batch_process_agents', args=[agent_type, input_data_list])

        
        return {
            "batch_task_id": task.id,
            "status": "queued",
            "message": f"Batch of {len(requests)} tasks has been queued"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))