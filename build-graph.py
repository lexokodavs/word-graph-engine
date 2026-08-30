import sqlite3
from collections import defaultdict
import time

start_time = time.time()
conn = sqlite3.connect("word-graph.db")

cursor = conn.cursor()
cursor.execute("PRAGMA synchronous = OFF")
cursor.execute("PRAGMA journal_mode = MEMORY")
# Create tables
cursor.execute("""
    CREATE TABLE IF NOT EXISTS nodes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        word TEXT UNIQUE NOT NULL
    )
    """)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS edges (
        source_id INTEGER NOT NULL,
        target_id INTEGER NOT NULL,
        PRIMARY KEY (source_id, target_id),
        FOREIGN KEY (source_id) REFERENCES nodes (id),
        FOREIGN KEY (target_id) REFERENCES nodes (id)
    )
    """)

# buckets { pattern : [ list of ids ] }
buckets = defaultdict(list)
wcount = 0
ecount = 0

with open("words.txt") as f:
    for line in f:
        #parse the word
        word = line.strip().upper()
        if not word:
            continue
        #insert the word in table
        cursor.execute("INSERT INTO nodes (word) values (?)",[word])
        id = cursor.lastrowid
        wcount+=1

        #generate edges
        new_edges = set()
        for i in range(len(word)):
            pattern = word[:i] + '_' + word[i+1:]
            buckets[pattern].append(id)
            for node in buckets[pattern]:
                new_edges.add((id,node))
                new_edges.add((node,id))
                ecount += 1
        if new_edges:
            cursor.executemany("INSERT OR IGNORE INTO edges (source_id, target_id) VALUES (?, ?);", new_edges)
conn.commit()
conn.close()

print(f"Finished! Inserted {wcount} nodes and {ecount * 2} directed edges in {time.time() - start_time:.2f} seconds.")
