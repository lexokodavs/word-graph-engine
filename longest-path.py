import sqlite3
from collections import deque

def find_graph_diameter(db_path="word-graph.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    print("1. Loading graph into memory...")

    # Load all nodes
    cursor.execute("SELECT id, word FROM nodes")
    id_to_word = {row[0]: row[1] for row in cursor.fetchall()}

    # Load all edges into an adjacency list
    adj_list = {node_id: [] for node_id in id_to_word}
    cursor.execute("SELECT source_id, target_id FROM edges")
    for src, tgt in cursor.fetchall():
        adj_list[src].append(tgt)
        adj_list[tgt].append(src)  # Ensure undirected

    conn.close()

    nodes = list(id_to_word.keys())
    total_nodes = len(nodes)
    print(f"Graph loaded: {total_nodes} nodes.")
    print("2. Calculating longest shortest path (this may take 10-30 seconds)...\n")

    global_max_length = 0
    best_path = []

    # Run BFS from EVERY node to find the furthest possible destination
    for i, start_id in enumerate(nodes):
        if i % 500 == 0 and i > 0:
            print(f"Processed {i}/{total_nodes} words...")

        # Standard BFS setup
        queue = deque([start_id])
        visited = {start_id}
        parent = {start_id: None}
        furthest_node = start_id

        while queue:
            current_id = queue.popleft()
            furthest_node = current_id  # The last node popped is the furthest

            for neighbor in adj_list[current_id]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current_id
                    queue.append(neighbor)

        # Reconstruct path to the furthest node found from this start_id
        path = []
        curr = furthest_node
        while curr is not None:
            path.append(curr)
            curr = parent[curr]

        # If this path is longer than our global record, save it
        if len(path) > global_max_length:
            global_max_length = len(path)
            best_path = path

    # Reverse path so it goes from start -> target
    best_path.reverse()

    # Map IDs back to words
    word_path = [id_to_word[n_id] for n_id in best_path]

    print("\n" + "="*40)
    print(" LONGEST SHORTEST PATH (GRAPH DIAMETER)")
    print("="*40)
    print(f"Length: {global_max_length - 1} steps")
    print(f"Start:  {word_path[0]}")
    print(f"Target: {word_path[-1]}")
    print("\nPath:")
    print(" -> ".join(word_path))

if __name__ == "__main__":
    find_graph_diameter()
