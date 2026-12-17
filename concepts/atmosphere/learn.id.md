# Atmosfer (`aerospace.fundamentals.atmosphere`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Menjelaskan pengertian atmosfer planet serta peran gravitasi dan gerak termal molekul dalam membentuk distribusinya.
2. Mengidentifikasi lima lapisan utama atmosfer Bumi (troposfer, stratosfer, mesosfer, termosfer, dan eksosfer) beserta pola perubahan suhunya.
3. Membedakan tekanan atmosfer, suhu, dan rapat massa (kerapatan) udara secara fisis dan matematis.
4. Menjelaskan hubungan hukum gas ideal dan kesetimbangan hidrostatik secara konseptual dan tak berdimensi.
5. Membedakan pengamatan atmosfer nyata dari model referensi ideal serta memahami batasan penggunaannya.

## 2. Penjelasan Intuitif

Bayangkan atmosfer Bumi sebagai lautan udara sangat dalam yang menyelimuti planet kita, sementara kita hidup di dasarnya. Seperti penyelam yang merasakan tekanan air semakin besar di kedalaman karena berat kolom air di atasnya, kita di permukaan laut merasakan tekanan atmosfer akibat berat seluruh kolom udara di atas kepala kita. Semakin tinggi kita naik, semakin sedikit massa udara di atas kita, sehingga tekanan dan kerapatan terus menurun hingga perlahan memudar ke ruang antarplanet.

## 3. Definisi Istilah Kedirgantaraan

- **Atmosfer Planet:** Selubung gas yang terikat gravitasi di sekeliling planet atau satelit alami [@wallace2006_atmospheric].
- **Tekanan Atmosfer ($P$):** Gaya normal per satuan luas akibat tumbukan molekul gas, bersatuan pascal (Pa; meteorologi sering memakai 1 hPa = 100 Pa) [@bipm2026_si_brochure].
- **Rapat Massa Udara / Kerapatan ($\rho$):** Massa udara per satuan volume (kg m⁻³).
- **Suhu Termodinamika ($T$):** Ukuran energi kinetik rata-rata gerak acak molekul gas dalam satuan SI kelvin (K) [@bipm2026_si_brochure].
- **Kesetimbangan Hidrostatik:** Kondisi ideal saat gaya gradien tekanan ke atas mengimbangi berat gravitasi kolom udara ke bawah [@wallace2006_atmospheric].
- **Tinggi Skala ($H$):** Ketinggian karakteristik tempat tekanan pada kolom gas bersuhu seragam turun menjadi $1/e \approx 36{,}8\%$ dari nilai awalnya.

## 4. Dasar Fisika dan Matematika

Pada skala mikroskopis, molekul gas bergerak acak sangat cepat dan saling bertumbukan [@openstax_up1_2016]. Gravitasi menarik molekul menuju pusat Bumi, sementara gerak termal cenderung menyebarkannya ke atas. Semua besaran mengikuti standar SI [@bipm2026_si_brochure]: konversi suhu Celsius ke kelvin adalah tepat $T/\mathrm{K} = t/^\circ\mathrm{C} + 273{,}15$, dan 1 hPa = 100 Pa.

## 5. Penjelasan Atmosfer dan Stratifikasi

Udara kering dekat permukaan tersusun terutama atas 78,084% nitrogen (N₂), 20,946% oksigen (O₂), 0,934% argon (Ar), serta gas jejak seperti CO₂ dan uap air yang kadarnya berubah-ubah [@nasa_earth_factsheet_2024; @noaa_gml_co2_2026]. Berdasarkan profil suhu vertikal, atmosfer Bumi dibagi menjadi lima lapisan utama [@noaa2026_layers].

| Lapisan | Perkiraan Ketinggian | Tren Suhu | Ciri Fisik Utama |
| :--- | :--- | :--- | :--- |
| Troposfer | 0 hingga ~12 km (~6 km kutub; ~18–20 km khatulistiwa) | Menurun terhadap ketinggian | Dipanaskan dari permukaan Bumi; memuat sebagian besar massa udara, uap air, awan, dan cuaca [@noaa2026_layers]. |
| Stratosfer | ~12 hingga ~50 km | Meningkat terhadap ketinggian | Ozon menyerap radiasi ultraviolet Matahari sehingga suhu naik dan konveksi vertikal terhambat [@noaa2026_layers]. |
| Mesosfer | ~50 hingga ~85 km | Menurun terhadap ketinggian | Mencapai suhu terdingin atmosfer di dekat mesopause; umumnya menjadi tempat meteor terbakar [@noaa2026_layers]. |
| Termosfer | ~85 hingga ~600 km | Meningkat tajam | Molekul sangat renggang menyerap sinar-X dan UV ekstrem; suhu kinetik tinggi tetapi udara amat tipis [@noaa2026_layers]. |
| Eksosfer | ~600 hingga ~10.000 km | Memudar ke antariksa | Tumbukan antarmolekul sangat jarang; atom ringan berkecepatan tinggi dapat lepas ke ruang antarplanet [@noaa2026_layers]. |

## 6. Analogi dengan Batasan yang Jelas

Bayangkan sepuluh bantal busa ditumpuk vertikal: bantal terbawah paling terkompresi (rapat dan bertekanan tinggi) karena menopang sembilan bantal di atasnya, sedangkan bantal teratas paling renggang. **Batasan analogi:** Gas atmosfer tidak diam seperti busa padat—molekulnya terus bergerak acak, memuai saat dipanaskan, mengalir membentuk angin, dan mengalami kondensasi uap air.

## 7. Penjelasan Persamaan

Hukum gas ideal $P = \rho R_{\mathrm{spec}} T$ menunjukkan bahwa pada tekanan yang sama, kenaikan suhu $T$ menurunkan kerapatan $\rho$. Dalam bentuk rasio tak berdimensi untuk komposisi tetap, $\rho/\rho_{\mathrm{ref}} = (P/P_{\mathrm{ref}})/(T/T_{\mathrm{ref}})$. Kesetimbangan hidrostatik $dP/dz = -\rho g$ menegaskan tekanan selalu turun ketika ketinggian $z$ bertambah [@wallace2006_atmospheric]. Untuk kolom gas ideal bersuhu seragam, integrasi keduanya menghasilkan peluruhan eksponensial isotermal $P(z)/P_{\mathrm{ref}} = \exp(-z/H)$ dengan $H = R_{\mathrm{spec}} T / g$.

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Konversi SI:** Ubah 15,0 °C ke kelvin dan 1013,25 hPa ke pascal. Diperoleh $T = 15{,}0 + 273{,}15 = 288{,}15$ K dan $P = 1013{,}25 \times 100 = 101\,325$ Pa.
2. **Rasio Kerapatan Tak Berdimensi Sintetis:** Misalkan kondisi atmosfer sintetis memiliki $P/P_{\mathrm{ref}} = 0{,}5$ dan $T/T_{\mathrm{ref}} = 0{,}8$ dengan komposisi tetap. Substitusi ke $\rho/\rho_{\mathrm{ref}} = (P/P_{\mathrm{ref}})/(T/T_{\mathrm{ref}})$ memberi $0{,}5 / 0{,}8 = 0{,}625$ (62,5% dari kerapatan acuan).
3. **Rasio Tinggi Skala Planet Sintetis:** Untuk planet hipotetis dengan $T/T_{\mathrm{ref}} = 1{,}5$, $g/g_{\mathrm{ref}} = 0{,}5$, dan $M/M_{\mathrm{ref}} = 1{,}2$, diperoleh $H/H_{\mathrm{ref}} = 1{,}5 / (0{,}5 \times 1{,}2) = 1{,}5 / 0{,}6 = 2{,}5$.

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Ilmu Bumi (`earth-science.atmosphere.weather-climate`) mempelajari cuaca troposfer, siklus air, dan dinamika iklim—termasuk pengukuran CO₂ di Mauna Loa sebesar 426,69 ppm pada Oktober 2026 [@noaa_gml_co2_2026]. Astronomi membandingkan atmosfer planet lain: tinggi skala dan gravitasi menjelaskan mengapa planet raksasa yang dingin menahan gas ringan, sedangkan Bulan hampir tanpa atmosfer [@openstax_astronomy2e_2022]. Dalam kedirgantaraan, kerapatan udara langsung menjadi masukan bagi konsep berikutnya (`aerospace.fundamentals.aerodynamics`).

## 10. Kesalahan Pemahaman Umum

Kesalahan yang sering muncul adalah menganggap tekanan dan kerapatan selalu berubah sebanding, padahal udara panas pada tekanan sama lebih renggang daripada udara dingin [@faa2023_phak]. Kesalahan lain adalah membayangkan batas lapisan atmosfer sebagai dinding kaku—nyatanya ketinggian tropopause bervariasi dari ~6 km di kutub hingga ~18–20 km di khatulistiwa [@noaa2026_layers]—serta mengira termosfer terasa panas menyengat bagi manusia padahal kepadatan molekulnya terlalu kecil untuk hantaran kalor signifikan [@noaa2026_layers].

## 11. Latihan Konseptual

1. Mengapa suhu di stratosfer meningkat seiring bertambahnya ketinggian, berlawanan dengan troposfer?
2. Jelaskan secara fisis mengapa udara lembap memiliki kerapatan sedikit lebih rendah daripada udara kering pada tekanan dan suhu yang sama.
3. Apa perbedaan utama antara pengamatan atmosfer nyata dan *U.S. Standard Atmosphere, 1976*?

## 12. Latihan Numerik (Nonoperasional Sintetis)

1. Konversikan suhu −56,5 °C ke satuan SI kelvin.
2. Pada kolom gas isotermal ideal, berapa rasio tekanan $P/P_{\mathrm{ref}}$ pada ketinggian ternormalisasi $z/H = 2$?
3. Suatu keadaan gas ideal sintetis memiliki $P/P_{\mathrm{ref}} = 0{,}4$ dan $T/T_{\mathrm{ref}} = 0{,}8$. Hitung $\rho/\rho_{\mathrm{ref}}$.

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Ozon di stratosfer menyerap radiasi UV Matahari dan mengubahnya menjadi energi termal sehingga bagian atas stratosfer lebih hangat daripada bagian bawahnya [@noaa2026_layers].
2. **Konseptual 2:** Massa molar uap air (~18 g mol⁻¹) lebih kecil daripada massa molar rata-rata udara kering (~28,97 g mol⁻¹), sehingga penggantian sebagian molekul udara kering oleh uap air menurunkan massa per satuan volume [@faa2023_phak].
3. **Konseptual 3:** Pengamatan nyata merekam dinamika cuaca, kelembapan, musim, lintang, dan tren gas jejak, sedangkan *U.S. Standard Atmosphere, 1976* adalah profil rata-rata lintang menengah yang statis dan kering sebagai patokan ilmiah [@ussa1976].
4. **Numerik 1:** $T = -56{,}5 + 273{,}15 = 216{,}65$ K.
5. **Numerik 2:** $P/P_{\mathrm{ref}} = e^{-2} \approx 0{,}1353$.
6. **Numerik 3:** $\rho/\rho_{\mathrm{ref}} = 0{,}4 / 0{,}8 = 0{,}50$.

## 14. Batasan Model

Model isotermal dan atmosfer standar mengabaikan cuaca lokal, angin vertikal, awan, kelembapan, variasi lintang, dan pemanasan badai Matahari. Di ketinggian sangat tinggi, hipotesis fluida kontinum tidak lagi berlaku. Materi ini ditujukan khusus bagi literasi sains sipil dan **tidak boleh** dipakai untuk tabel kinerja pesawat, kalibrasi altimeter, atau perencanaan penerbangan operasional.

## 15. Kesimpulan

Atmosfer adalah medium gas terstratifikasi yang diatur gravitasi dan termodinamika. Memahami perbedaan antara tekanan, suhu, dan kerapatan beserta batas model ideal menjadi pijakan utama untuk mempelajari aerodinamika dan gerak di ruang dekat Bumi.
