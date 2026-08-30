# word-graph-engine
Modular Python &amp; SQLite word-ladder solver with automated web scraping, graph construction, and web server visualization.
# Word Graph Engine & Pathfinding Solver

An end-to-end pipeline that scrapes dictionary data, constructs single-letter mutation graphs in SQLite, and computes optimal word transformations via Breadth-First Search (BFS).

## Architecture & Pipeline

1. **Data Acquisition (`fetch-data.py`, `parse-data.py`)**  
   Scrapes 4-letter word lists and parses clean tokenized words into `words.txt`.
2. **Graph Construction (`build-graph.py`)**  
   Computes Hamming-distance single-letter mutations and populates the SQLite graph (`word-graph.db`).
3. **Pathfinding Engine (`find-path.py`, `find-all-paths.py`, `longest-path.py`)**  
   Executes BFS algorithms over the database nodes to compute shortest transformation paths.
4. **Web Server & UI (`server.py`, `index.html`)**  
   Serves an interactive web interface for visualizing graph traversals.

## Setup & Running

```bash
# 1. Fetch data and build dictionary
python fetch-data.py
python parse-data.py

# 2. Build the SQLite graph database
python build-graph.py

# 3. Start the local visualization server
python server.py
