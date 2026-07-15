"""
TaskFlow — Aplicação web de gerenciamento de tarefas ágil.

Interface web (Kanban) + API REST construída com Flask.
Consome a lógica de negócio do módulo task_manager.
"""
from flask import Flask, render_template, request, redirect, url_for, jsonify

from task_manager import TaskManager, Status, Priority


def create_app() -> Flask:
    """Application factory — facilita os testes automatizados."""
    app = Flask(__name__)
    manager = TaskManager()

    # Popula algumas tarefas de exemplo ao iniciar
    _seed(manager)

    # ---------------- ROTAS WEB (Kanban) ----------------
    @app.route("/")
    def index():
        """Página principal: renderiza o quadro Kanban."""
        board = {
            Status.TODO: manager.list_by_status(Status.TODO),
            Status.IN_PROGRESS: manager.list_by_status(Status.IN_PROGRESS),
            Status.DONE: manager.list_by_status(Status.DONE),
        }
        return render_template(
            "index.html",
            board=board,
            statuses=list(Status),
            priorities=list(Priority),
            stats=manager.count_by_status(),
        )

    @app.route("/add", methods=["POST"])
    def add():
        """Cria uma nova tarefa a partir do formulário."""
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority_str = request.form.get("priority", Priority.MEDIUM.value)
        if title:
            priority = _parse_priority(priority_str)
            manager.create_task(title, description, priority)
        return redirect(url_for("index"))

    @app.route("/move/<int:task_id>/<status>")
    def move(task_id: int, status: str):
        """Move uma tarefa para outra coluna do Kanban."""
        new_status = _parse_status(status)
        if new_status:
            manager.move_task(task_id, new_status)
        return redirect(url_for("index"))

    @app.route("/delete/<int:task_id>")
    def delete(task_id: int):
        """Remove uma tarefa."""
        manager.delete_task(task_id)
        return redirect(url_for("index"))

    @app.route("/edit/<int:task_id>", methods=["POST"])
    def edit(task_id: int):
        """Edita uma tarefa a partir do formulário web."""
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority_str = request.form.get("priority")
        priority = _parse_priority(priority_str) if priority_str else None
        manager.update_task(
            task_id,
            title=title if title else None,
            description=description if description else None,
            priority=priority,
        )
        return redirect(url_for("index"))

    # ---------------- API REST (JSON) ----------------
    @app.route("/api/tasks", methods=["GET"])
    def api_list():
        """Retorna todas as tarefas em JSON."""
        return jsonify([t.to_dict() for t in manager.list_tasks()])

    @app.route("/api/tasks", methods=["POST"])
    def api_create():
        """Cria uma tarefa via API."""
        data = request.get_json(silent=True) or {}
        title = data.get("title", "").strip()
        if not title:
            return jsonify({"error": "O título é obrigatório."}), 400
        priority = _parse_priority(data.get("priority", Priority.MEDIUM.value))
        task = manager.create_task(title, data.get("description", ""), priority)
        return jsonify(task.to_dict()), 201

    @app.route("/api/tasks/<int:task_id>", methods=["GET"])
    def api_get(task_id: int):
        """Retorna uma tarefa específica."""
        task = manager.get_task(task_id)
        if task is None:
            return jsonify({"error": "Tarefa não encontrada."}), 404
        return jsonify(task.to_dict())

    @app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
    def api_delete(task_id: int):
        """Remove uma tarefa via API."""
        if manager.delete_task(task_id):
            return jsonify({"message": "Tarefa removida."}), 200
        return jsonify({"error": "Tarefa não encontrada."}), 404

    @app.route("/api/tasks/<int:task_id>", methods=["PUT"])
    def api_update(task_id: int):
        """Atualiza uma tarefa via API REST."""
        data = request.get_json(silent=True) or {}
        priority = _parse_priority(data["priority"]) if data.get("priority") else None
        task = manager.update_task(
            task_id,
            title=data.get("title"),
            description=data.get("description"),
            priority=priority,
        )
        if task is None:
            return jsonify({"error": "Tarefa não encontrada."}), 404
        return jsonify(task.to_dict())

    @app.route("/api/stats", methods=["GET"])
    def api_stats():
        """Retorna as métricas do quadro."""
        return jsonify(manager.count_by_status())

    # Guarda o manager acessível para os testes
    app.manager = manager
    return app


# ---------------- Funções auxiliares ----------------
def _parse_status(value: str):
    """Converte string em Status (aceita nome ou valor)."""
    for s in Status:
        if value in (s.name, s.value):
            return s
    return None


def _parse_priority(value: str):
    """Converte string em Priority (aceita nome ou valor)."""
    for p in Priority:
        if value in (p.name, p.value):
            return p
    return Priority.MEDIUM


def _seed(manager: TaskManager):
    """Popula tarefas de exemplo para demonstração."""
    t1 = manager.create_task(
        "Configurar repositório no GitHub",
        "Criar estrutura inicial e README",
        Priority.HIGH,
    )
    manager.move_task(t1.id, Status.DONE)

    t2 = manager.create_task(
        "Implementar CRUD de tarefas",
        "Create, Read, Update e Delete",
        Priority.HIGH,
    )
    manager.move_task(t2.id, Status.IN_PROGRESS)

    manager.create_task(
        "Configurar GitHub Actions",
        "Pipeline de CI com testes automatizados",
        Priority.MEDIUM,
    )


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
