from pathlib import Path
import random
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from btree import SizeBTree
from class_node import FSNode, NODE_FILE

rng = random.Random(2026)
sizes = [rng.randint(1, 100000) for _ in range(1000)]
min_size, max_size = 20000, 40000

for order in (3, 16, 128):
    bt = SizeBTree(order=order)
    for i, size in enumerate(sizes):
        bt.insert(FSNode(i, f"file_{i:04d}.txt", NODE_FILE, size=size))

    results = bt.range_search(min_size, max_size)
    print(f"Order {order:>3} => Jumlah node yang dikunjungi: {bt.visited_nodes}")