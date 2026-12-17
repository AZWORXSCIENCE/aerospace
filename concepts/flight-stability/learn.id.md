# Kestabilan Penerbangan (`aerospace.fundamentals.flight-stability`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Mendefinisikan kesetimbangan, gangguan (*perturbation*), serta perilaku stabil, netral, dan tak stabil.
2. Membedakan kestabilan statis (kecenderungan awal) dan kestabilan dinamis (perkembangan terhadap waktu dan redaman).
3. Mengklasifikasikan relasi rekurensi skalar tak berdimensi $x_{n+1} = r x_n$ ke dalam perilaku konvergen, netral, divergen, dan berosilasi.
4. Memahami istilah sumbu orientasi angguk (*pitch*), guling (*roll*), dan geleng (*yaw*) beserta kaitannya dengan kestabilan longitudinal, lateral, dan direksional.
5. Membedakan kestabilan dari keterkendalian (*controllability*) serta membedakan kestabilan matematis abstrak dari keselamatan penerbangan nyata.

## 2. Penjelasan Intuitif

Bayangkan sebuah kelereng diam dalam keadaan setimbang. Di dasar mangkuk, senggolan kecil segera memunculkan kecenderungan kembali ke dasar (stabil statis positif). Di meja datar, kelereng diam di tempat barunya tanpa kembali maupun menjauh (netral). Di puncak mangkuk terbalik, senggolan sekecil apa pun membuat kelereng terus menggelinding makin jauh (tak stabil). Bagaimana gerak kelereng berkembang seiring waktu—apakah mengecil akibat gesekan (redaman) atau terus berayun—menggambarkan **kestabilan dinamis** [@faa2023_phak; @nelson1998_stability].

## 3. Definisi Istilah Kedirgantaraan

- **Kesetimbangan Rotasi:** Kondisi saat jumlah semua momen putar terhadap pusat gravitasi bernilai nol ($\sum M_{\mathrm{cg}} = 0$, satuan N m) [@bipm2026_si_brochure].
- **Kestabilan Statis:** Kecenderungan *awal* sistem sesaat setelah mengalami gangguan kecil [@nelson1998_stability].
- **Kestabilan Dinamis:** Perilaku *riwayat waktu* gangguan—apakah amplitudo mengecil (teredam), konstan, atau membesar [@nelson1998_stability; @faa2023_phak].
- **Redaman (*Damping*):** Pelepasan energi yang memperkecil amplitudo osilasi dari waktu ke waktu [@taylor2005_mechanics].
- **Keterkendalian (*Controllability*):** Kemampuan sistem merespons masukan kendali secara terarah—berbeda secara ilmiah dari kestabilan pasif [@nelson1998_stability].

Tiga istilah rotasi utama terhadap sumbu yang berpotongan di pusat gravitasi dirangkum pada tabel berikut [@nasa_grc_bga_2024]:

| Gerak Rotasi | Sumbu Putar Utama | Perubahan Orientasi | Kategori Kestabilan |
| :--- | :--- | :--- | :--- |
| Angguk (*Pitch*) | Sumbu lateral (sayap-ke-sayap) | Hidung naik atau turun | Kestabilan longitudinal |
| Guling (*Roll*) | Sumbu longitudinal (ekor-ke-hidung) | Ujung sayap naik atau turun | Kestabilan lateral |
| Geleng (*Yaw*) | Sumbu vertikal (tegak lurus sayap) | Hidung menoleh kiri atau kanan | Kestabilan direksional |

## 4. Dasar Fisika dan Matematika

Untuk mempelajari perilaku gangguan secara matematis tanpa memodelkan pesawat nyata, digunakan persamaan beda skalar linear tak berdimensi $x_{n+1} = r x_n$ dengan kesetimbangan $x_{\mathrm{eq}} = 0$ [@elaydi1999_difference]. Solusi eksaknya adalah $x_n = r^n x_0$: bila $|r| < 1$, gangguan meluruh menuju 0 (stabil asimtotis); bila $|r| = 1$, besar gangguan tetap sama (stabil netral); bila $|r| > 1$, gangguan menjauh tak terbatas untuk $x_0 \neq 0$ (tak stabil); dan bila $r < 0$, tanda $x_n$ berganti di tiap langkah (berosilasi).

## 5. Penjelasan Kestabilan Statis vs. Dinamis

Kestabilan statis positif adalah **syarat perlu, tetapi belum cukup**, agar sistem pasif linear stabil secara dinamis [@nelson1998_stability]. Sistem dapat memiliki gaya pemulih awal (stabil statis), tetapi bila redamannya negatif, ayunannya melewati titik setimbang dengan amplitudo yang makin membesar (tak stabil dinamis). Sebaliknya, sistem yang sejak awal menjauh (tak stabil statis) tidak mungkin pulih sendiri secara pasif.

## 6. Analogi dengan Batasan yang Jelas

Ayunan yang disimpangkan lalu dilepas selalu ditarik gravitasi kembali ke tengah (stabil statis), dan hambatan udara mengecilkan ayunannya hingga berhenti (stabil dinamis). **Batasan analogi:** Gerak benda terbang nyata terjadi dalam tiga dimensi dengan enam derajat kebebasan yang saling terkopel serta dipengaruhi aliran udara tak linear—jauh lebih kompleks daripada bandul atau deret skalar satu variabel.

## 7. Penjelasan Persamaan

1. **Rekurensi Skalar:** $x_{n+1} = r x_n \implies x_n = r^n x_0$.
2. **Osilator Diskrit Teredam:** $x_n = x_0 \rho^n \cos(n\omega)$, dengan faktor selubung $\rho > 0$ ($\rho < 1$ teredam, $\rho = 1$ tak teredam, $\rho > 1$ divergen) dan langkah fase $\omega$ (rad).

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Peluruhan Monoton:** Untuk $x_0 = 1{,}0$ dan $r = 0{,}5$, diperoleh barisan $[1{,}0;\; 0{,}5;\; 0{,}25;\; 0{,}125;\; 0{,}0625]$ yang mengecil monoton menuju 0 karena $|r| = 0{,}5 < 1$.
2. **Osilasi Teredam:** Untuk $x_0 = 2{,}0$ dan $r = -0{,}5$, barisan $[2{,}0;\; -1{,}0;\; 0{,}5;\; -0{,}25]$ berganti tanda di tiap langkah sambil menyusut menuju 0.
3. **Osilasi Divergen:** Untuk $x_0 = 1{,}0$ dan $r = -1{,}5$ pada $n = 3$, $x_3 = 1{,}0 \times (-1{,}5)^3 = -3{,}375$: gangguan membesar sambil berosilasi karena $|r| > 1$.

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Konsep kesetimbangan dan kestabilan sangat penting dalam Ilmu Bumi (kestabilan atmosfer vertikal terhadap konveksi di troposfer/stratosfer) maupun astronomi (kestabilan jangka panjang orbit benda langit dan titik kesetimbangan gravitasi).

## 10. Kesalahan Pemahaman Umum

Kesalahan umum meliputi menyamakan kestabilan statis dengan kestabilan dinamis [@nelson1998_stability], mengira kestabilan alami yang sangat besar selalu memudahkan manuver [@faa2023_phak], serta menyamakan kondisi matematis $|r| < 1$ pada model sederhana dengan keselamatan terbang nyata yang bergantung pada kekuatan struktur, *stall*, turbulensi, dan sistem operasional.

## 11. Latihan Konseptual

1. Jelaskan bagaimana suatu sistem dapat bersifat stabil secara statis tetapi tidak stabil secara dinamis.
2. Pasangkan istilah gerak angguk, guling, dan geleng dengan kategori kestabilannya (longitudinal, lateral, direksional).

## 12. Latihan Numerik (Abstrak Tak Berdimensi)

1. Klasifikasikan perilaku kestabilan untuk $r = +1{,}0$, $r = -1{,}0$, dan $r = -1{,}2$.
2. Hitung $x_n = 1{,}0 \times (0{,}5)^n \cos(n\pi/2)$ untuk $n = 0, 1, 2, 3, 4$.

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Setelah gangguan awal, sistem cenderung kembali ke titik setimbang (stabil statis), tetapi redaman negatif membuat ayunan melewati titik setimbang dengan amplitudo yang terus membesar dari siklus ke siklus [@nelson1998_stability].
2. **Konseptual 2:** Angguk (*pitch*) $\leftrightarrow$ longitudinal; guling (*roll*) $\leftrightarrow$ lateral; geleng (*yaw*) $\leftrightarrow$ direksional [@nasa_grc_bga_2024].
3. **Numerik 1:** $r = +1{,}0$: stabil netral (pergeseran konstan); $r = -1{,}0$: stabil netral (osilasi tak teredam); $r = -1{,}2$: tak stabil (osilasi divergen).
4. **Numerik 2:** $n=0 \to 1{,}0$; $n=1 \to 0{,}0$; $n=2 \to -0{,}25$; $n=3 \to 0{,}0$; $n=4 \to +0{,}0625$.

## 14. Batasan Model

Seluruh persamaan diskrit pada modul ini merupakan analogi matematis tak berdimensi dan **bukan** model pesawat nyata. Perancangan sistem kendali terbang, ukuran bidang kendali, penyetelan *gain*, keseimbangan pesawat, serta analisis keselamatan operasional berada di luar ruang lingkup penelitian ini.

## 15. Kesimpulan

Kestabilan membedakan respons pasif sistem terhadap gangguan melalui kecenderungan statis dan evolusi dinamis, menjadi penghubung konseptual antara mekanika kesetimbangan dan dinamika sistem.
