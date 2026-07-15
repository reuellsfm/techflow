# 📋 TaskFlow — Sistema de Gerenciamento Ágil de Tarefas

Sistema web de gerenciamento de tarefas baseado em metodologias ágeis, desenvolvido para a **TechFlow Solutions** como solução para uma startup de logística que precisa acompanhar seu fluxo de trabalho em tempo real.

> Projeto da disciplina de **Engenharia de Software** — aplicando versionamento, desenvolvimento ágil, automação de testes e integração contínua.

---

## 🎯 Objetivo do Projeto

Desenvolver um sistema que permita:

- Acompanhar o fluxo de trabalho em tempo real através de um quadro **Kanban**
- Priorizar tarefas críticas (Alta, Média, Baixa)
- Monitorar o desempenho da equipe com métricas por coluna
- Gerenciar o ciclo completo das tarefas (criar, mover, editar, excluir)

---

## 📦 Escopo Inicial

O sistema contempla um **CRUD completo de tarefas** integrado a um quadro Kanban com três colunas (**A Fazer**, **Em Progresso**, **Concluído**), oferecendo:

- Interface web para gestão visual das tarefas
- API REST para integração com outros sistemas
- Sistema de prioridades
- Painel de métricas (contagem por status)

---

## 🔄 Metodologia Ágil Adotada

Este projeto utiliza a metodologia **Kanban**, complementada por práticas do **Scrum**:

| Prática | Como foi aplicada |
|---|---|
| **Quadro Kanban** | Colunas A Fazer → Em Progresso → Concluído no GitHub Projects |
| **Cards de tarefa** | Cada funcionalidade vira um card rastreável |
| **Fluxo visual** | O andamento do trabalho é visível a qualquer momento |
| **Commits incrementais** | Entregas pequenas e frequentes (integração contínua) |
| **Limitação de WIP** | Foco em concluir antes de começar novas tarefas |

A escolha do Kanban se justifica pela natureza do projeto: fluxo contínuo de tarefas, com prioridades mutáveis — cenário típico de uma startup de logística.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.12** — linguagem principal
- **Flask 3.0** — framework web (interface + API REST)
- **Pytest** — testes automatizados
- **GitHub Actions** — integração contínua (CI/CD)
- **flake8** — validação de qualidade do código
- **HTML/CSS** — interface do quadro Kanban

---

## 📁 Estrutura do Projeto

```
techflow/
├── src/
│   ├── app.py                 # Aplicação Flask (web + API)
│   ├── task_manager.py        # Lógica de negócio (CRUD + Kanban)
│   └── templates/
│       └── index.html         # Interface do quadro Kanban
├── tests/
│   ├── test_task_manager.py   # Testes unitários (CRUD)
│   └── test_app.py            # Testes de integração (API)
├── docs/
│   ├── uml_casos_de_uso.png   # Diagrama UML de casos de uso
│   ├── uml_classes.png        # Diagrama UML de classes
│   └── screenshot_kanban.png  # Captura da interface
├── .github/
│   └── workflows/
│       └── ci.yml             # Pipeline de CI (GitHub Actions)
├── requirements.txt           # Dependências
├── pytest.ini                 # Configuração dos testes
└── README.md                  # Este arquivo
```

---

## 🚀 Como Executar o Sistema

### Pré-requisitos
- Python 3.10 ou superior

### Passos

```bash
# 1. Clonar o repositório
git clone https://github.com/SEU_USUARIO/techflow.git
cd techflow

# 2. Instalar as dependências
pip install -r requirements.txt

# 3. Executar a aplicação
cd src
python app.py
```

Acesse **http://localhost:5000** no navegador para ver o quadro Kanban.

---

## 🧪 Como Executar os Testes

```bash
# Roda todos os testes automatizados
pytest

# Com detalhes (verboso)
pytest -v
```

Os testes cobrem todas as operações CRUD, o fluxo Kanban, as validações e a API REST. **Total: 28 testes automatizados.**

---

## ⚙️ Integração Contínua (CI/CD)

O projeto usa **GitHub Actions** para rodar automaticamente os testes a cada `push` ou `pull request`. O pipeline (`.github/workflows/ci.yml`):

1. Configura o ambiente Python
2. Instala as dependências
3. Executa todos os testes com Pytest
4. Valida a qualidade do código com flake8

Isso garante que nenhum código quebrado seja integrado à branch principal — um princípio fundamental da Engenharia de Software moderna.

---

## 🔄 Gestão de Mudanças — Alteração de Escopo

Durante o desenvolvimento, foi simulada uma **mudança de escopo** solicitada pelo cliente, conforme acontece em projetos ágeis reais.

### 📌 Mudança solicitada
> *"Além de gerenciar as tarefas, precisamos visualizar rapidamente quantas tarefas estão em cada etapa, para monitorar o desempenho da equipe."*

### ✅ Como foi gerenciada

1. **Novo card no Kanban:** foi criado o card *"Implementar painel de métricas"* na coluna "A Fazer".
2. **Implementação:** adicionado o método `count_by_status()` no `TaskManager` e o endpoint `/api/stats`, além do painel visual de contadores na interface.
3. **Testes:** novos testes foram escritos para a funcionalidade (`test_contagem_por_status`, `test_api_stats`).
4. **Commit dedicado:** a mudança foi registrada em um commit próprio, com mensagem descritiva.

Essa mudança demonstra a **adaptabilidade** que as metodologias ágeis proporcionam: em vez de resistir à alteração, o processo a absorve de forma organizada e rastreável.

---

## 👤 Autor

**Reuell Serafim de Lima Queiroz**
Disciplina: Engenharia de Software · 2026

---

## 📄 Licença

Projeto acadêmico distribuído sob a licença MIT.
