"""
Testes de integração da aplicação web (API Flask).

Validam as rotas HTTP e a API REST do TaskFlow.
"""
import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app import create_app


@pytest.fixture
def client():
    """Cliente de teste do Flask."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# ---------------- ROTAS WEB ----------------
def test_pagina_inicial_carrega(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "TaskFlow".encode() in resp.data


def test_adicionar_tarefa_via_form(client):
    resp = client.post("/add", data={
        "title": "Nova via form",
        "description": "teste",
        "priority": "Alta",
    }, follow_redirects=True)
    assert resp.status_code == 200
    assert "Nova via form".encode() in resp.data


# ---------------- API REST ----------------
def test_api_listar_tarefas(client):
    resp = client.get("/api/tasks")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    # o seed cria 3 tarefas
    assert len(data) >= 3


def test_api_criar_tarefa(client):
    resp = client.post("/api/tasks", json={
        "title": "Tarefa via API",
        "priority": "Alta",
    })
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["title"] == "Tarefa via API"
    assert data["priority"] == "Alta"


def test_api_criar_tarefa_sem_titulo_falha(client):
    resp = client.post("/api/tasks", json={"description": "sem titulo"})
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_api_buscar_tarefa_existente(client):
    # cria uma tarefa e busca
    criar = client.post("/api/tasks", json={"title": "Buscar API"})
    task_id = criar.get_json()["id"]
    resp = client.get(f"/api/tasks/{task_id}")
    assert resp.status_code == 200
    assert resp.get_json()["title"] == "Buscar API"


def test_api_buscar_tarefa_inexistente(client):
    resp = client.get("/api/tasks/9999")
    assert resp.status_code == 404


def test_api_deletar_tarefa(client):
    criar = client.post("/api/tasks", json={"title": "Deletar API"})
    task_id = criar.get_json()["id"]
    resp = client.delete(f"/api/tasks/{task_id}")
    assert resp.status_code == 200
    # confirma que sumiu
    assert client.get(f"/api/tasks/{task_id}").status_code == 404


def test_api_stats(client):
    resp = client.get("/api/stats")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "A Fazer" in data
    assert "Em Progresso" in data
    assert "Concluído" in data


def test_api_atualizar_tarefa(client):
    criar = client.post("/api/tasks", json={"title": "Original"})
    task_id = criar.get_json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"title": "Editada"})
    assert resp.status_code == 200
    assert resp.get_json()["title"] == "Editada"


def test_api_atualizar_tarefa_inexistente(client):
    resp = client.put("/api/tasks/9999", json={"title": "X"})
    assert resp.status_code == 404
