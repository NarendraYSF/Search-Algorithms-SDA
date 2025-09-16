# Search Algorithms Comprehensive Implementation

Implementasi lengkap berbagai algoritma pencarian dengan simulasi, visualisasi, dan analisis kompleksitas.

## 📋 Daftar Algoritma yang Diimplementasikan

### 1. Array Search Algorithms
- **Linear Search** - O(n)
- **Binary Search** - O(log n) 
- **Jump Search** - O(√n)
- **Exponential Search** - O(log n)
- **Interpolation Search** - O(log log n) rata-rata
- **Fibonacci Search** - O(log n)
- **Ternary Search** - O(log₃ n)

### 2. Graph Search Algorithms
- **BFS (Breadth-First Search)** - O(V + E)
- **DFS (Depth-First Search)** - O(V + E)

### 3. String Matching Algorithms
- **KMP (Knuth-Morris-Pratt)** - O(n + m)
- **Rabin-Karp** - O(n + m) rata-rata

### 4. Machine Learning Search
- **K-Nearest Neighbors (KNN)** - O(n)

## 🚀 Cara Menjalankan

### Menjalankan Program Utama (Interaktif)
```bash
python main_search_algorithms.py
```

### Menjalankan Algoritma Individual
```bash
# Linear Search
python linear_search.py

# Binary Search
python binary_search.py

# Jump Search
python jump_search.py

# Exponential Search
python exponential_search.py

# Interpolation Search
python interpolation_search.py

# Fibonacci Search
python fibonacci_search.py

# Ternary Search
python ternary_search.py

# Graph Searches (BFS & DFS)
python graph_searches.py

# String Matching (KMP & Rabin-Karp)
python string_matching.py

# K-Nearest Neighbors
python knn_search.py
```

## 📁 Struktur File

```
├── README.md                    # Dokumentasi proyek
├── main_search_algorithms.py    # Program utama dengan menu interaktif
├── linear_search.py             # Linear Search implementation
├── binary_search.py             # Binary Search implementation
├── jump_search.py               # Jump Search implementation
├── exponential_search.py        # Exponential Search implementation
├── interpolation_search.py      # Interpolation Search implementation
├── fibonacci_search.py          # Fibonacci Search implementation
├── ternary_search.py            # Ternary Search implementation
├── graph_searches.py            # BFS & DFS implementation
├── string_matching.py           # KMP & Rabin-Karp implementation
└── knn_search.py               # K-Nearest Neighbors implementation
```

## 🎯 Fitur Utama

### Untuk Setiap Algoritma:
1. **Implementasi Lengkap** - Kode yang dapat dijalankan
2. **Visualisasi Step-by-Step** - Menampilkan proses pencarian
3. **Analisis Kompleksitas** - Pengukuran waktu dan jumlah operasi
4. **Simulasi Berbagai Skenario** - Test case yang beragam
5. **Perbandingan Performa** - Komparasi dengan algoritma lain

### Linear Search
- ✅ Simulasi pada array sorted dan unsorted
- ✅ Analisis best, average, worst case
- ✅ Perbandingan performa berbagai ukuran array

### Binary Search
- ✅ Implementasi iteratif dan rekursif
- ✅ Visualisasi proses pembagian array
- ✅ Simulasi pencarian di posisi kiri, tengah, kanan
- ✅ Perbandingan dengan linear search

### Jump Search
- ✅ Kalkulasi ukuran langkah optimal (√n)
- ✅ Visualisasi fase jumping dan linear search
- ✅ Perbandingan berbagai ukuran langkah
- ✅ Analisis efisiensi

### Exponential Search
- ✅ Demonstrasi ekspansi range secara eksponensial
- ✅ Simulasi pada array besar
- ✅ Visualisasi proses range finding
- ✅ Perbandingan dengan binary search

### Interpolation Search
- ✅ Prediksi posisi berdasarkan nilai elemen
- ✅ Simulasi pada distribusi uniform dan non-uniform
- ✅ Analisis worst case scenario
- ✅ Perbandingan dengan binary search

### Fibonacci Search
- ✅ Penggunaan deret Fibonacci untuk pembagian array
- ✅ Visualisasi proses pembagian
- ✅ Analisis properti matematika
- ✅ Perbandingan dengan binary search

### Ternary Search
- ✅ Pembagian array menjadi 3 bagian
- ✅ Perbandingan dengan binary search
- ✅ Analisis overhead komparasi
- ✅ Diskusi use cases praktis

### BFS & DFS
- ✅ Implementasi pada graf
- ✅ Visualisasi traversal step-by-step
- ✅ Pencarian shortest path (BFS)
- ✅ Deteksi connected components
- ✅ Perbandingan karakteristik kedua algoritma

### String Matching
- ✅ KMP dengan LPS array computation
- ✅ Rabin-Karp dengan rolling hash
- ✅ Visualisasi pattern matching process
- ✅ Analisis hash collision handling
- ✅ Perbandingan performa

### K-Nearest Neighbors
- ✅ Implementasi linear search untuk KNN
- ✅ Support multiple distance metrics
- ✅ Klasifikasi dengan confidence scoring
- ✅ Visualisasi 2D search
- ✅ Analisis pemilihan nilai K

## 📊 Analisis Kompleksitas

| Algoritma | Time Complexity | Space Complexity | Catatan |
|-----------|----------------|------------------|---------|
| Linear Search | O(n) | O(1) | Bekerja pada array tidak terurut |
| Binary Search | O(log n) | O(1) | Memerlukan array terurut |
| Jump Search | O(√n) | O(1) | Ukuran langkah optimal √n |
| Exponential Search | O(log n) | O(1) | Baik untuk pencarian tidak terbatas |
| Interpolation Search | O(log log n)* | O(1) | *Distribusi uniform |
| Fibonacci Search | O(log n) | O(1) | Tanpa operasi pembagian |
| Ternary Search | O(log₃ n) | O(1) | Pembagian 3 arah |
| BFS | O(V + E) | O(V) | Shortest path di graf tidak berbobot |
| DFS | O(V + E) | O(V) | Traversal efisien memori |
| KMP | O(n + m) | O(m) | Pattern matching string |
| Rabin-Karp | O(n + m)* | O(1) | *Kasus rata-rata |
| KNN | O(n·d) | O(n·d) | Algoritma lazy learning |

## 🎓 Tujuan Pembelajaran

### Pemahaman Algoritma
- Memahami cara kerja berbagai algoritma pencarian
- Menganalisis trade-off antara algoritma
- Memilih algoritma yang tepat untuk masalah spesifik

### Analisis Kompleksitas
- Memahami notasi Big O
- Menganalisis best, average, dan worst case
- Mengukur performa praktis vs teoritis

### Implementasi
- Menulis kode yang efisien dan readable
- Debugging dan optimisasi algoritma
- Testing dengan berbagai input

### Visualisasi
- Memahami proses algoritma secara visual
- Mengidentifikasi bottleneck performa
- Membandingkan behavior algoritma

## 🔧 Requirements

- Python 3.6 atau lebih baru
- Library standar Python (tidak memerlukan instalasi tambahan)

## 📝 Cara Penggunaan

1. **Clone atau download** project ini
2. **Jalankan program utama** dengan `python main_search_algorithms.py`
3. **Pilih algoritma** yang ingin dipelajari dari menu
4. **Ikuti simulasi** dan analisis yang ditampilkan
5. **Eksperimen** dengan mengubah parameter atau data

## 🎯 Target Pengguna

- **Mahasiswa** yang belajar algoritma dan struktur data
- **Developer** yang ingin memahami algoritma pencarian
- **Educator** yang mengajar algoritma dengan visualisasi
- **Interview preparation** untuk coding interviews

## 📈 Contoh Output

```
BINARY SEARCH VISUALIZATION - Searching for 15
============================================================
Array: [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]

Step 1:
  Range: [0, 12]
  Middle index: 6
  Middle value: 13
  Visual: ▢▢▢▢▢▢●▢▢▢▢▢▢
  Array:   1  3  5  7  9 11 13 15 17 19 21 23 25
  13 < 15, search right half

Step 2:
  Range: [7, 12]
  Middle index: 9
  Middle value: 19
  Visual:        ▢▢●▢▢▢
  19 > 15, search left half

Step 3:
  Range: [7, 8]
  Middle index: 7
  Middle value: 15
  Visual:        ●▢
  ✓ Found 15 at index 7!
```

## 🤝 Kontribusi

Proyek ini dibuat untuk tujuan edukasi. Kontribusi berupa:
- Perbaikan bug
- Penambahan visualisasi
- Optimisasi algoritma
- Dokumentasi tambahan

## 📞 Support

Jika mengalami masalah atau memiliki pertanyaan, silakan:
1. Baca dokumentasi dengan teliti
2. Cek contoh penggunaan di setiap file
3. Jalankan program individual untuk debugging

## 🏆 Hasil Pembelajaran

Setelah menyelesaikan studi algoritma ini, Anda akan mampu:
- ✅ Memahami 12 algoritma pencarian fundamental
- ✅ Menganalisis kompleksitas waktu dan ruang
- ✅ Memilih algoritma optimal untuk kasus tertentu
- ✅ Mengimplementasikan algoritma dari nol
- ✅ Melakukan optimisasi performa
- ✅ Memvisualisasikan proses algoritma

Happy Learning! 🚀🔍
