"""
Módulo de gerenciamento de tarefas (Task Manager).

Implementa o CRUD (Create, Read, Update, Delete) de tarefas de um
sistema ágil, com suporte ao fluxo Kanban: A Fazer -> Em Progresso -> Concluído.

Este é o núcleo de regras de negócio do TaskFlow, usado tanto pela
aplicação web (Flask) quanto pelos testes automatizados.
"""
from datetime import datetime
from enum import Enum
from typing import Optional


class Status(str, Enum):
    """Colunas do quadro Kanban."""
    TODO = "A Fazer"
    IN_PROGRESS = "Em Progresso"
    DONE = "Concluído"


class Priority(str, Enum):
    """Níveis de prioridade das tarefas."""
    LOW = "Baixa"
    MEDIUM = "Média"
    HIGH = "Alta"


class Task:
    """Representa uma tarefa no sistema."""

    def __init__(self, task_id: int, title: str, description: str = "",
                 priority: Priority = Priority.MEDIUM,
                 status: Status = Status.TODO):
        if not title or not title.strip():
            raise ValueError("O título da tarefa não pode ser vazio.")
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.priority = priority
        self.status = status
        self.created_at = datetime.now()
        self.updated_at = self.created_at

    def to_dict(self) -> dict:
        """Serializa a tarefa para dicionário (útil para JSON/API)."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', status='{self.status.value}')"


class TaskManager:
    """
    Gerenciador de tarefas — coração do sistema.

    Mantém as tarefas em memória e oferece operações CRUD completas,
    além de mover tarefas entre as colunas do Kanban.
    """

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    # ---------------- CREATE ----------------
    def create_task(self, title: str, description: str = "",
                    priority: Priority = Priority.MEDIUM) -> Task:
        """Cria uma nova tarefa e a adiciona ao quadro (coluna A Fazer)."""
        task = Task(self._next_id, title, description, priority)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    # ---------------- READ ----------------
    def get_task(self, task_id: int) -> Optional[Task]:
        """Retorna uma tarefa pelo ID, ou None se não existir."""
        return self._tasks.get(task_id)

    def list_tasks(self) -> list[Task]:
        """Lista todas as tarefas cadastradas."""
        return list(self._tasks.values())

    def list_by_status(self, status: Status) -> list[Task]:
        """Lista as tarefas de uma coluna específica do Kanban."""
        return [t for t in self._tasks.values() if t.status == status]

    # ---------------- UPDATE ----------------
    def update_task(self, task_id: int, title: str = None,
                    description: str = None,
                    priority: Priority = None) -> Optional[Task]:
        """Atualiza os campos de uma tarefa existente."""
        task = self.get_task(task_id)
        if task is None:
            return None
        if title is not None:
            if not title.strip():
                raise ValueError("O título não pode ser vazio.")
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        if priority is not None:
            task.priority = priority
        task.updated_at = datetime.now()
        return task

    def move_task(self, task_id: int, new_status: Status) -> Optional[Task]:
        """Move uma tarefa para outra coluna do Kanban."""
        task = self.get_task(task_id)
        if task is None:
            return None
        task.status = new_status
        task.updated_at = datetime.now()
        return task

    # ---------------- DELETE ----------------
    def delete_task(self, task_id: int) -> bool:
        """Remove uma tarefa. Retorna True se removeu, False se não existia."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    # ---------------- MÉTRICAS ----------------
    def count_by_status(self) -> dict:
        """Retorna a contagem de tarefas por coluna (para dashboards)."""
        return {
            status.value: len(self.list_by_status(status))
            for status in Status
        }

    def total_tasks(self) -> int:
        """Total de tarefas no sistema."""
        return len(self._tasks)
