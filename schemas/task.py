"""
Task and Response Schemas
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from enum import Enum


class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium" 
    HIGH = "high"


class HITLStatus(Enum):
    PENDING = "pending_approval"
    APPROVED = "approved"
    EDITED = "edited"
    REJECTED = "rejected"


@dataclass
class Task:
    tool: str
    action: str
    args: Dict[str, Any]
    risk_level: Optional[RiskLevel] = None
    description: str = ""


@dataclass
class TaskResult:
    task: Task
    success: bool
    output: Any
    error: Optional[str] = None


@dataclass
class AgentResponse:
    status: str  # "completed", "needs_approval", "error"
    tasks: Optional[List[Task]] = None
    results: Optional[List[TaskResult]] = None
    message: str = ""