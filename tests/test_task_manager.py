"""
Testes unitários do módulo task_manager.

Cobrem todas as operações CRUD, o fluxo Kanban e as validações.
Executados automaticamente pelo GitHub Actions a cada push.
"""
import sys
import os
import pytest

# Permite importar o módulo de src/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from task_manager import TaskManager, Task, Status, Priority


@pytest.fixture
def manager():
    """Cria um gerenciador limpo para cada teste."""
    return TaskManager()


# ---------------- CREATE ----------------
def test_criar_tarefa(manager):
    task = manager.create_task("Minha tarefa")
    assert task.id == 1
    assert task.title == "Minha tarefa"
    assert task.status == Status.TODO  # começa em "A Fazer"
    assert manager.total_tasks() == 1


def test_criar_tarefa_com_prioridade(manager):
    task = manager.create_task("Urgente", "desc", Priority.HIGH)
    assert task.priority == Priority.HIGH


def test_criar_tarefa_titulo_vazio_lanca_erro(manager):
    with pytest.raises(ValueError):
        manager.create_task("")


def test_criar_tarefa_titulo_espacos_lanca_erro(manager):
    with pytest.raises(ValueError):
        manager.create_task("   ")


def test_ids_sao_incrementais(manager):
    t1 = manager.create_task("Tarefa 1")
    t2 = manager.create_task("Tarefa 2")
    t3 = manager.create_task("Tarefa 3")
    assert [t1.id, t2.id, t3.id] == [1, 2, 3]


# ---------------- READ ----------------
def test_buscar_tarefa_existente(manager):
    task = manager.create_task("Buscar")
    encontrada = manager.get_task(task.id)
    assert encontrada is not None
    assert encontrada.title == "Buscar"


def test_buscar_tarefa_inexistente_retorna_none(manager):
    assert manager.get_task(999) is None


def test_listar_todas_as_tarefas(manager):
    manager.create_task("T1")
    manager.create_task("T2")
    assert len(manager.list_tasks()) == 2


def test_listar_por_status(manager):
    t1 = manager.create_task("Todo")
    t2 = manager.create_task("Progresso")
    manager.move_task(t2.id, Status.IN_PROGRESS)

    todos = manager.list_by_status(Status.TODO)
    progresso = manager.list_by_status(Status.IN_PROGRESS)

    assert len(todos) == 1
    assert len(progresso) == 1
    assert todos[0].id == t1.id


# ---------------- UPDATE ----------------
def test_atualizar_titulo(manager):
    task = manager.create_task("Antigo")
    manager.update_task(task.id, title="Novo")
    assert manager.get_task(task.id).title == "Novo"


def test_atualizar_prioridade(manager):
    task = manager.create_task("Tarefa")
    manager.update_task(task.id, priority=Priority.HIGH)
    assert manager.get_task(task.id).priority == Priority.HIGH


def test_atualizar_tarefa_inexistente_retorna_none(manager):
    assert manager.update_task(999, title="X") is None


def test_atualizar_com_titulo_vazio_lanca_erro(manager):
    task = manager.create_task("Válido")
    with pytest.raises(ValueError):
        manager.update_task(task.id, title="")


# ---------------- MOVE (Kanban) ----------------
def test_mover_tarefa_entre_colunas(manager):
    task = manager.create_task("Mover")
    manager.move_task(task.id, Status.IN_PROGRESS)
    assert manager.get_task(task.id).status == Status.IN_PROGRESS
    manager.move_task(task.id, Status.DONE)
    assert manager.get_task(task.id).status == Status.DONE


def test_mover_tarefa_inexistente_retorna_none(manager):
    assert manager.move_task(999, Status.DONE) is None


# ---------------- DELETE ----------------
def test_deletar_tarefa(manager):
    task = manager.create_task("Deletar")
    assert manager.delete_task(task.id) is True
    assert manager.get_task(task.id) is None


def test_deletar_tarefa_inexistente_retorna_false(manager):
    assert manager.delete_task(999) is False


# ---------------- MÉTRICAS ----------------
def test_contagem_por_status(manager):
    t1 = manager.create_task("A")
    t2 = manager.create_task("B")
    t3 = manager.create_task("C")
    manager.move_task(t2.id, Status.IN_PROGRESS)
    manager.move_task(t3.id, Status.DONE)

    contagem = manager.count_by_status()
    assert contagem["A Fazer"] == 1
    assert contagem["Em Progresso"] == 1
    assert contagem["Concluído"] == 1


def test_serializacao_para_dict(manager):
    task = manager.create_task("Serializar", "desc", Priority.HIGH)
    d = task.to_dict()
    assert d["title"] == "Serializar"
    assert d["priority"] == "Alta"
    assert d["status"] == "A Fazer"
    assert "created_at" in d
