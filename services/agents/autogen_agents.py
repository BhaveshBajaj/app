"""AutoGen-based agents for document processing workflows - Legacy compatibility module."""

# Import the new modular structure for backward compatibility
from services.agents.base_agent import BaseAutoGenAgent as AutoGenDocumentAgent
from services.agents.summarization_agent import SummarizationAgent as AutoGenSummarizationAgent
from services.agents.entity_agent import EntityAgent as AutoGenEntityAgent
from services.agents.qa_agent import QAAgent as AutoGenQAAgent
from services.agents.validation_agent import ValidationAgent as AutoGenValidationAgent
from services.agents.workflow_orchestrator import WorkflowOrchestrator as AutoGenWorkflowOrchestrator

# Maintain backward compatibility
__all__ = [
    "AutoGenDocumentAgent",
    "AutoGenSummarizationAgent",
    "AutoGenEntityAgent", 
    "AutoGenQAAgent",
    "AutoGenValidationAgent",
    "AutoGenWorkflowOrchestrator"
]
