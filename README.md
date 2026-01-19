# Text-to-SQL Query Interface

Convert plain English queries into SQL and run them on a SQLite database using FastAPI, with an interactive web UI. Fully dockerized for easy deployment.

⚡ Features

Natural language → SQL conversion

Filters: age, salary, department, date

Top N results, ordering, BETWEEN filters

Parameterized queries (safe)

Interactive HTML UI with query examples

Dockerized for quick deployment

🚀 Quick Start (Docker)
### Build and run
docker compose up --build


API: http://localhost:8000

Open ui/index.html in browser

📡 API Endpoints
Endpoint	Method	Description
/	GET	Health check & examples
/query	POST	Execute natural language query


Example POST /query:

{ "text": "top 5 users from engineering and hr" }

🛠 Dev / Local
pip install -r requirements.txt
uvicorn app.main:app --reload


Open ui/index.html in browser.