import collections
import sqlite3
import sys
import time

# 1. Handle Command Line Arguments
args = sys.argv[1:]

if len(args) == 0:
    print("Error: No arguments provided.")
    print("Usage:")
    print("  python script.py <SOURCE>")
    print("  python script.py <SOURCE> <TARGET>")
    sys.exit(1)
elif len(args) == 1:
    start_word = args[0]
    target_word = "POOP"
else:
    start_word = args[0]
    target_word = args[1]

# Convert to uppercase for database consistency
start_word = start_word.upper()
target_word = target_word.upper()

conn = sqlite3.connect("word-graph.db")
cursor = conn.cursor()

print("Loading database into memory...")
t0 = time.time()

# 2. Fetch word-to-ID and ID-to-word mappings
cursor.execute("SELECT id, word FROM nodes")
node_rows = cursor.fetchall()
word_to_id = {word: node_id for node_id, word in node_rows}
id_to_word = {node_id: word for node_id, word in node_rows}

start_id = word_to_id.get(start_word)
target_id = word_to_id.get(target_word)

if not start_id or not target_id:
    if not start_id:
        print(f"Error: Start word '{start_word}' not found in database.")
    if not target_id:
        print(f"Error: Target word '{target_word}' not found in database.")
    sys.exit(1)

# 3. Build Adjacency List (In-Memory Graph)
cursor.execute("SELECT source_id, target_id FROM edges")
graph = collections.defaultdict(list)
for src, tgt in cursor.fetchall():
    graph[src].append(tgt)

conn.close()
print(f"Graph loaded in {time.time() - t0:.2f} seconds.\n")

# 4. BFS for Shortest Paths Only
queue = collections.deque([(start_id, [start_id], {start_id})])
path_count = 0
shortest_length = None

print(f"Searching for all shortest paths from '{start_word}' to '{target_word}'...\n")
t_search = time.time()

while queue:
    curr_id, path, visited = queue.popleft()

    # STOP CONDITION: If current path is longer than the shortest path found, stop the search
    if shortest_length is not None and len(path) > shortest_length:
        break

    # Target reached
    if curr_id == target_id:
        if shortest_length is None:
            shortest_length = len(path)  # Record the shortest length found

        path_count += 1
        words = [id_to_word[nid] for nid in path]
        print(f"Path {path_count} (Length {len(words)}): " + " -> ".join(words))
        continue  # Don't extend paths beyond the target

    # Explore neighbors
    for neighbor in graph.get(curr_id, []):
        if neighbor not in visited:
            # Only enqueue if it won't exceed shortest_length (when already known)
            if shortest_length is None or len(path) + 1 <= shortest_length:
                queue.append((neighbor, path + [neighbor], visited | {neighbor}))

search_time = time.time() - t_search

# 5. Display Summary
if path_count > 0:
    print(f"\nDone! Found {path_count} shortest path(s) of length {shortest_length}.")
    print(f"Time taken to find all shortest paths: {search_time:.4f} seconds.")
else:
    print(f"\nNo path found between '{start_word}' and '{target_word}'.")
    print(f"Time elapsed: {search_time:.4f} seconds.")
