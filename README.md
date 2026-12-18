# CLI_Virtual_File_Explorer_ASD

Repo ini adalah publikasi dari tugas studi kasus CLI Virtual File Explorer mata kuliah Algoritma dan Struktur Data.

Program ini simulasi file system in-memory berbasis CLI dengan empat struktur data buatan sendiri: Hash Table, BST, B-Tree, dan Directed Graph.

## Struktur Folder

```text
Notebooks/                  
├── experiment_bst.ipynb    # notebook + grafik hasil
└── experiment_btree.ipynb  # notebook + grafik hasil
src/
├── bst.py                # isi folder (urut nama)
├── btree.py              # indeks ukuran file
├── class_node.py         # node dir, file, symlink
├── experiment_bst.py     # eksperimen BST 
├── experiment_btree.py   # eksperimen B-Tree
├── filesystem.py         # logika utama VFS
├── graph.py              # relasi folder & symlink
├── hash_table.py         # lookup path
└── main.py               # CLI
AI_DISCLOSURE.md
README.md
Report Final Project SDA.pdf

```

## Cara Menjalankan

Program utama dan eksperimen cuma pakai Python bawaan. Library `matplotlib` hanya perlu diinstal kalau mau menampilkan grafik di notebook.


Jalankan eksperimen:

```bash
python Experiments/experiment_bst.py
python Experiments/experiment_btree.py
```

File notebook ada di folder `Notebooks/`, tinggal buka lalu jalankan **Run All**.

## Perintah CLI

- `mkdir <name>`: buat folder
- `touch <name> --size <n>`: buat file berukuran `n` byte
- `cd [path]`: pindah folder (tanpa argumen balik ke `/`)
- `ls`: tampilkan isi folder terurut berdasarkan nama
- `stat <path>`: lihat detail node
- `ln <target> <name>`: buat symlink
- `tree [--follow-links]`: tampilkan struktur folder dan deteksi cycle
- `find --size <min>..<max>`: cari file berdasarkan rentang ukuran
- `rm <name>`: hapus file, symlink, atau folder kosong
- `check`: cek konsistensi antar struktur data
- `help`: daftar perintah
- `exit`: keluar dari program

## Hasil Eksperimen (1.000 file, demgan seed 2026)

BST (insert terurut VS acak):
- Terurut: tinggi `1000`, node dikunjungi `499501`
- Acak: tinggi `22`, node dikunjungi `10763`

B-Tree (`find 20000..40000`, ukuran acak `1..100000`, ketemu `187` file):
- Order `3`: `153` node dikunjungi
- Order `16`: `20` node dikunjungi
- Order `128`: `4` node dikunjungi

## Tim

Muhammad Zulhaydar Omar Rafiq & Zaidan Alfaiz Sofyan

## Lainnya

- Video demo (Youtube): https://youtu.be/s14uZRImJUU
- Laporan: folder `Report/`
- Catatan penggunaan AI: `AI_DISCLOSURE.md`
