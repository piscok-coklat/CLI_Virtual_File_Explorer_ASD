from pathlib import Path
import random
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from bst import FolderBST
from class_node import FSNode, NODE_FILE

names = [f"file_{i:04d}.txt" for i in range(1000)]

bst_sorted = FolderBST()
for i, name in enumerate(names):
    bst_sorted.insert(FSNode(i, name, NODE_FILE))

random_names = names[:]
random.Random(2026).shuffle(random_names)
bst_random = FolderBST()
for i, name in enumerate(random_names):
    bst_random.insert(FSNode(i, name, NODE_FILE))

print(f"Terurut => Tinggi: {bst_sorted.get_height()}, Jumlah node yang dikunjungi: {bst_sorted.visited_count}")
print(f"Acak    => Tinggi: {bst_random.get_height()}, Jumlah node yang dikunjungi: {bst_random.visited_count}")