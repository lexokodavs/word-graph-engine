import sqlite3
from collections import deque
import sys

target = "POOP"
if len(sys.argv)<2:
    print("no argument provided")
elif len(sys.argv) > 2:
    target = sys.argv[2].upper()

start = sys.argv[1].upper()

conn = sqlite3.connect("word-graph.db")
cursor = conn.cursor()

cursor.execute("select id from nodes where word = ?", (start,))
start_id = cursor.fetchone()[0]

cursor.execute("select id from nodes where word = ?", (target,))
target_id = cursor.fetchone()[0]

cursor.execute("select target_id from edges where source_id = ?", (start_id,))

visited = {start_id}
queue = deque([start_id])
parent = {}
found = False
while queue:
    node = queue.popleft()
    cursor.execute("select target_id from edges where source_id = ?", (node,))
    neighbors = [row[0] for row in cursor.fetchall()]
    for neighbor in neighbors:
        if neighbor not in visited:
            queue.append(neighbor)
            parent[neighbor] = node
            visited.add(neighbor)
            if neighbor == target_id:
                found = True
                break
    if found: break
path = ""
if found:
    path_ids = []
    curr = target_id

    while curr != start_id:
        path_ids.append(curr)
        curr = parent[curr]
    path_ids.append(start_id)

    path_ids.reverse()

    words = []
    for node_id in path_ids:
        cursor.execute("SELECT word FROM nodes WHERE id = ?", (node_id,))
        words.append(cursor.fetchone()[0])

    print(" -> ".join(words))
else:
    print(f"No path found between {start} and {target}")

conn.close()
