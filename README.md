# Tugas Berbasis Proyek Teori Peluang (CAK2GAB3) - Distribusi Binomial

Dataset: Sleep Health and Lifestyle (374 baris). Deadline makalah: 31 Desember 2026 pukul 23.59 WIB.

## Pembagian

| Anggota | Skenario | Kriteria sukses | n | Bagian makalah |
|---|---|---|---|---|
| Drajat Akbar Dzakwan | 1 | Sleep Disorder selain None | 10 | Bab I, 4.1, sampul, penyatuan dan format akhir |
| Alan Dharma Saputra Setiawan | 2 | Stress Level >= 7 | 8 | Bab II, 4.2 |
| Arya Tirafi | 3 | Quality of Sleep >= 8 | 12 | Bab III, 4.3 |
| Mikhael Yusak | 4 | Daily Steps >= 8000 | 10 | 4.4, Bab V, Daftar Pustaka, Lampiran |

## Isi folder

- `data/` dataset CSV asli
- `analisis/analisis_binomial.py` skrip analisis, keluaran di `analisis/hasil/`
- `Excel_Binomial_Teori_Peluang.xlsx` sheet Data, Parameter, Skenario 1 sampai 4, Per Pekerjaan, PMF per Pekerjaan, Per Pekerjaan S2, dan PMF per Pekerjaan S2
- `gambar/` logo, grafik PMF, dan grafik peluang per pekerjaan (Skenario 1 dan Skenario 2)
- `bukti/` screenshot Excel dan terminal untuk lampiran

## Persiapan (Windows)

Lakukan sekali saja di awal.

1. Pasang Git: unduh dari https://git-scm.com/download/win dan install dengan pilihan bawaan.
2. Pasang Python 3: unduh dari https://www.python.org/downloads/ . Saat installer terbuka, centang **Add python.exe to PATH** sebelum menekan Install.
3. Pasang Visual Studio Code: https://code.visualstudio.com/
4. Buka PowerShell atau Terminal, lalu atur identitas Git (pakai nama dan email akunmu di GitHub):

```
git config --global user.name "Nama Kamu"
git config --global user.email "emailmu@contoh.com"
git config --global core.autocrlf true
```

5. Terima undangan collaborator dari Drajat (cek email atau https://github.com/DrajatAkbarr/Tubes-teori-peluang/invitations ), lalu ambil repo:

```
git clone https://github.com/DrajatAkbarr/Tubes-teori-peluang.git
cd Tubes-teori-peluang
code .
```

Saat `git clone` atau `git push` pertama kali, jendela login GitHub akan muncul di browser. Login di situ, tidak perlu memasukkan password di terminal.

6. Pasang pustaka grafik (opsional, hanya untuk membuat gambar PMF):

```
pip install matplotlib
```

Kalau `pip` tidak dikenali, pakai `py -m pip install matplotlib`.

## Menjalankan skrip

Di terminal VS Code (menu Terminal > New Terminal), dari folder repo:

```
python analisis\analisis_binomial.py
```

Kalau `python` tidak dikenali, coba `py analisis\analisis_binomial.py`. Jangan pakai `python3`, karena perintah itu tidak ada di Windows.

Hasil teks ada di `analisis/hasil/` dan gambar di `gambar/`. Skrip tetap jalan tanpa `matplotlib`, hanya gambarnya yang tidak dibuat.

Pengguna macOS atau Linux memakai `python3 analisis/analisis_binomial.py`.

## Menambah skenario sendiri

- Skrip: tambahkan satu entri baru di dictionary `SKENARIO` pada `analisis/analisis_binomial.py`, mengikuti entri `skenario_1` (isi `anggota`, `nama`, `kolom`, `sukses`, `n`, dan `k0` sampai `k4`). Jalankan ulang skripnya.
- Excel: di sheet `Parameter` tambahkan baris skenario barunya, lalu duplikat sheet `Skenario 1` (klik kanan pada tab, Duplicate), ubah judul, dan arahkan rujukan `Parameter!` ke baris skenariomu.

## Alur kerja tim

1. Sebelum mulai kerja: `git pull`
2. Kerjakan bagian masing-masing di cabang sendiri: `git switch -c alan-s2`
3. Simpan: `git add analisis bukti Excel_Binomial_Teori_Peluang.xlsx` lalu `git commit -m "Skenario 2: tulis bagian 4.2"` lalu `git push -u origin alan-s2`
4. Buka Pull Request ke `main` di GitHub, gabungkan setelah dicek satu orang lain.
5. Setelah digabung, kembali ke `main` dan ambil versi terbaru: `git switch main` lalu `git pull`

Jika Git menolak `git pull` karena ada perubahan lokal, simpan dulu perubahanmu dengan `git add` dan `git commit`, atau kabari di grup.

Hindari konflik: berkas `.xlsx` berformat biner dan tidak bisa digabung otomatis.
Satu orang saja yang mengedit Excel pada satu waktu (kabari di grup sebelum `git pull` dan edit),
dan tulis makalah di Google Docs (makalah tidak disimpan di repo ini). Simpan screenshot sendiri di `bukti/`
dengan nama `skenario2_excel.png`, `skenario2_terminal.png`, dan seterusnya.

Catatan Windows: tutup berkas Excel sebelum menjalankan `git pull` atau `git switch`, karena Excel mengunci berkas yang sedang terbuka dan Git akan gagal menimpanya.
