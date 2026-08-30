import sqlite3
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
import uvicorn

app = FastAPI()

def get_db():
    conn = sqlite3.connect("word-graph.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def read_root():
    return FileResponse("index.html")

@app.get("/api/graph")
def get_graph_data():
    conn = get_db()
    cursor = conn.cursor()

    # Fetch all nodes
    cursor.execute("SELECT id, word AS label FROM nodes")
    nodes = [dict(row) for row in cursor.fetchall()]

    # Fetch all unique undirected edges
    cursor.execute("SELECT source_id AS source, target_id AS target FROM edges WHERE source_id < target_id")
    links = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return {"nodes": nodes, "links": links}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
