# AI Disclosure

## Mata kuliah: Algoritma & Struktur Data
### Partner Project: Zaidan Alfaiz Sofyan & Muhammad Zulhaydar Omar Rafiq


### Link sesi AI chat

- zaidan: https://claude.ai/share/9135d9f6-3a1a-4c60-b634-616771337b75
- zul: https://chatgpt.com/share/6b180e71-8acc-83ec-a109-7597e29c81f0 (Alur Pengerjaan CLI)
       https://chatgpt.com/share/6b25053a-e310-83ec-b3aa-8b1c60fd7bd1 (Pembelajaran Fundamental HashTable, BST, B-tree, dan Graph)
       https://chatgpt.com/share/6b250557-ff70-83ec-85b2-d246eb12c239 (Kompleksitas Search BST) 
### Log pemakaian AI:

### Zaidan's Section
| File / function | Tool dan prompt persis | Output AI | Kesalahan atau keterbatasan (input, expected vs. actual) | Perubahan kalian (commit subject) | Verifikasi |
|---|---|---|---|---|---|
| studi-kasus-file-explorer.pdf | claude: bantu saya memahami soal ini, dan buatkan roadmap | penjelasan tugas, roadmap, beberapa hal penting soal ai disclosure, dll sebagai pengingat | sudah sesuai | menambahkan readme.md dan class node.py | menambahkan readme.md |
| studi-kasus-file-explorer.pdf | claude: makesure soal command | penjelasan tentang command dan memberikan contoh kerangka pseudocode | input dan output sudah sesuai | - | - |
| class_node.py | claude: menanyakan tentang kelas node dan memastikan penggunannya untuk menambahkan file class_node | penjelasan class node, isi dari class node, saran struktur file, dll | expected: penjelasan tentang class node. actual: diberikan structure file dan contoh code program nya  | commit class_node.py | class_node file pass |
| ai_disclodsure.md | claude: cara membuat ai disclosure dengan table yang sesuai dengan contoh dari pdf | pemberian penjelasan dan contoh penggunaan file markdown | sudah sesuai | commit ai_disclosure.md | ai_disclosure.md pass |
| ai_disclodsure.md | claude: cara membuat ai disclosure dengan table yang sesuai dengan contoh dari pdf | pemberian penjelasan dan contoh penggunaan file markdown | sudah sesuai | commit ai_disclosure.md | ai_disclosure.md pass |
| ai_disclodsure.md | claude: cara membuat ai disclosure dengan table yang sesuai dengan contoh dari pdf | pemberian penjelasan dan contoh penggunaan file markdown | sudah sesuai | commit ai_disclosure.md | ai_disclosure.md pass |
| graph.py | claude: menanyakan tentang graaph dan symlink/symbolic link | pemberian penjelasan dan contoh | sudah sesuai | - | pemahaman ulang tentang graph |
| filesystem.py | claude: menanyakan cara integrasi file struktur data agar bisa digunakan | pemberian penjelasan, kerangka code, dan pseudocode | sudah sesuai | - | - |
| filesystem.py & main.py | claude: menanyakan dan mengonfirmasi ulang untuk tentang cara menjalankan virtual file explorer agar berfungsi dengan baik | pemberian penjelasan sesuai yang dibutuhkan | sudah sesuai | - | - |
| filesystem.py & main.py | claude: konfirmasi ulang tentang file main dan filesystem agar bisa terintegrasi dan depedensi dengan class node | pemberian penjelasan, pemberian kerangka untuk kedua file tersebut | sudah sesuai | - | - |
| graph.py | claude: menanyakan code graph milik saya | pemberian penjelasan dan dan pengungkapan beberapa bug | sudah sesuai | commit graph | graph.py pass |
| filesystem.py & main.py | claude: aku mau membuat file main yang berisi command, dimana ketika ada salah ketik command akan muncul peringatan, begitupun ketika ingin menghapus file, dan berbagai peringatan maupun pemberitahuan ketika mengoperasikan virtual file eksplorer ini, bagaimana ya caranya? | pemberian penjelasan dan contoh code | sudah sesuai | commit filesystem.py dan main.py | virtual file explorer seharusnya sudah bisa digunakan |
| experiment 2.py | claude: aku sekarang ingin melaksanakan experiment  yang kedua karena itu adalah bagian ku, nah bagaimana ya caranya, aku sih ingin input file yang banyak sekaligus mungkin ribuan hingga puluhan ribu file dengan rentang ukuran dari terkecil sampai terbesar, apakah perlu membuat file terpisah, soalnya tidak mungkin jika input satu persatu, karna cukup ribet apalagi jumlah file nya banyak | pemberian penjelasan dan kerangka code | sudah sesuai | - | - |
| experiment 2.py | claude: kenapa diawal ada tulisan import random? fungsinya apa ya? lalu selain import dari btree, apakah perlu import dari class node? | pemberian penjelasan | sudah sesuai | commit experiment 2.py | experiment 2 pass|



### Zul's Section

| File / function | Tool dan prompt persis | Output AI | Kesalahan atau keterbatasan (input, expected vs. actual) | Perubahan kalian (commit subject) | Verifikasi |
|---|---|---|---|---|---|
| Tahap awal perencanaan (belum ada kode) | ChatGPT : "coba pahami dokumen tersebut dan berikan alur pengerjaannya" | Penjelasan alur tugas | Sudah sesuai | 5f0905c | Memahami kembali alur rancangan yang diberikan sambil melakukan pengujian implementasinya menggunakan referensi pada web DSA buatan Bapak Muhammad Ridho Kurniawan Pratama, S.Kom., M.T.I : https://dsa.ridhopratama.net/ |
| Pemahaman hash table (belum ada kode) | ChatGPT: "berapa time complexity dari hash table?" | Penjelasan kompleksitas hash table |Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Menahami kembali konsep kompleksitas hash table dan membandingkan hasil penjelasan dengan referensi DSA |
| Collision strategi linear probing (belum ada kode) | ChatGPT: "bagaimana dengan collision strategi linear probing?" | Penjelasan linear probing, proses strtegi collision, rumus probing | Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Menguji pemahaman proses insertion dan pencarian menggunakan inear probing melalui simulasi indeks hash table |
| Load factor dan probing (belum ada kode) | ChatGPT: "coba contohkan yang konkret? kenapa ga 7/7?" dan ChatGPT: "probing itu apakah saat mengetuk indeks atau saat geser geser?" | Penjelasan perhitungan load factor, serta pengertian probing sebagai proses pemeriksaan kandidat indeks | Sudah Sesuai | Tidak Tidak ada prrubahan kode/masih tahap pemahaman konsep | Menghitung kembali perhitungan load factor |
| Hash table – full path → Node (belum ada kode) | ChatGPT: ""Hash Table Full path → Node" apa artinya full path → node?" | Penjelasan penggunaan full path sebagai key untuk mengakses node melalui hash table, disertai contoh struktur direktori | Sduah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Mencocokkan pemahaman dengan konteks implementasi full path pada intruksi tugas |
| Pemahaman konsep BST Search Complexity (belum ada kode) | ChatGPT: "mengapa kalo kita punya 15 node di BST search complexity nya itu log(n)? atau 3?" | Penjelasan mengenai alasan BST memiliki search complexity O(log n) pada kondisi balanced, serta perbedaan antara tinggi tree dan time complexity | Sudah ssruai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Memahami kembali konsep tinggi BST, jumlah level, dan search complexity menggunakan contoh BST dengan 15 node |
| Pemahaman konsep logaritma pada BST (belum ada kode) | ChatGPT: "kenapa pakai log?" | Penjelasan bahwa logaritma digunakan karena proses pencarian pada balanced BST mengurangi kemungkinan pencarian sekitar setengah pada setiap level Disertai ilustrasi perhitungan log2(15) = 3.91 | Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Memverifikasi pemahaman melalui hubungan antara pembagian berulang, logaritma, dan jumlah level pada balanced BST |
| Binary Search Tree (BST) (belum ada kode) | ChatGPT: "jelaskan apa itu bst" | Penjelasan konsep BST, aturan Left < Parent < Right, Root, Child, proses Search, Time Complexity |Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Memahami kembali aturan BST dengan membuat simulasi penyisipan dan pencarian Node secara manual pada web DSA Pak Ridho |
| Tree Traversal (belum ada kode) | ChatGPT: "jelaskan poin 3 dulu baru poin 4" | Penjelasan inorder, preorder, dan postorder beserta urutan kunjungan Node dan kompleksitas | Sudah seusai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Menguji urutan traversal secara manual menggunakan contoh BST dan mencocokkan hasilnya dengan web DSA Pak Ridho |
| Balanced BST – AVL Tree (belum ada kode) | ChatGPT: "jelaskan rl lr di avl tree" | Penjelasan kasus Left Right (LR) dan Right Left (RL), serta gambar perubahan struktur Tree | Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Memahami lebih dalam simulasi LR dan RL dengan urutan insertion berbeda serta memeriksa kembali keseimbangan Tree |
| BTree dan B+Tree (belum ada kode) | ChatGPT: "apa itu btree?" dan "berikan btree vs b+tree apa? serta berikan gambar nya" | Penjelasan struktur BTree dan B+Tree, perbedaan penyimpanan key dan record, node splitting, linked leaf, serta ilustrasi konseptual nya | Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep langsung dari sesi ini | Membandingkan konsep B-Tree dan B+Tree melalui referensi DSA serta mempelajari kembali proses insertion dan splitting |
| Directed Graph, Containment, dan Symlink (belum ada kode) | ChatGPT: "sekarang jelaskan apa itu directed graph dan Containment dan symlink?" | Penjelasan directed graph, hubungan parent child pada containment, konsep symbolic ;ink, dangling symlink | Sudah sesuai | Tidak ada perubahan kode/masih tahap pemahaman konsep | Mengcocokan kembali representasi File System sebagai Tree dan Directed Graph serta memaha,i hubungan containment dengan symlink |
