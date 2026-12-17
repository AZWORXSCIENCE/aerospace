# Gerak Satelit (`aerospace.fundamentals.satellite-motion`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Mendefinisikan satelit alami dan satelit buatan serta membedakan gerak benda langit alami dari operasi rekayasa wahana antariksa.
2. Menerapkan perbandingan periode Kepler, gerak rata-rata (*mean motion*), dan periode sinodik pada sistem planet–bulan alami.
3. Menjelaskan konsep inklinasi dan bidang orbit dalam tiga dimensi serta pengaruh kerangka acuan pengamat terhadap gerak tampak.
4. Memahami interaksi pasang surut, rotasi sinkron, resonansi orbit (seperti resonansi Laplace 4:2:1 bulan-bulan Galilea), dan perturbasi.
5. Menjelaskan peran ilmiah satelit sipil (pengamatan Bumi dan astronomi antariksa) serta isu ilmiah-lingkungan sampah antariksa (*orbital debris*).

## 2. Penjelasan Intuitif

Bulan yang mengitari Bumi serta empat bulan besar Galilea (Io, Europa, Ganymede, Callisto) yang mengitari Jupiter adalah **satelit alami**—terbentuk oleh alam dan tunduk murni pada gravitasi serta interaksi pasang surut. Sebaliknya, satelit cuaca, pengamat iklim, dan teleskop antariksa adalah **satelit buatan** sipil yang memanfaatkan hukum gravitasi yang sama untuk mengamati Bumi dan alam semesta dari luar atmosfer [@openstax_astronomy2e_2022; @esa_copernicus_2026].

## 3. Definisi Istilah Kedirgantaraan

- **Satelit Alami vs. Buatan:** Satelit alami adalah benda langit pengorbit (bulan); satelit buatan adalah wahana ilmiah/teknologi buatan manusia.
- **Gerak Rata-Rata (*Mean Motion*, $n$):** Laju sudut orbit rata-rata $n = 2\pi/T$ (rad s⁻¹ atau rad hari⁻¹).
- **Inklinasi ($i$):** Sudut kemiringan bidang orbit terhadap bidang ekuator benda pusat (0°–180°): 0° ekuatorial searah (*prograde*), 90° polar, 90°–180° berlawanan arah (*retrograde*) [@curtis2020_orbital].
- **Periode Sinodik ($T_{\mathrm{syn}}$):** Selang waktu antarkonjungsi (kesejajaran ulang) dua benda sebidang yang mengorbit searah.
- **Rotasi Sinkron & Resonansi Orbit:** Akibat disipasi pasang surut, periode rotasi bulan sering terkunci sama dengan periode orbitnya; sedangkan resonansi terjadi saat rasio periode bulan-bulan bertetangga mendekati perbandingan bilangan bulat kecil [@murray1999_ssd].

## 4. Dasar Fisika dan Matematika

Untuk dua satelit alami bermassa jauh lebih kecil dari planet pusat yang sama ($m \ll M$), parameter gravitasi $\mu \approx GM$ saling meniadakan dalam Hukum III Kepler (`aerospace.fundamentals.orbital-mechanics`), menghasilkan $T_2 / T_1 = (a_2 / a_1)^{3/2}$. Bidang orbit 3D diwakili vektor normal satuan $\hat{h} = (\sin\Omega\sin i, -\cos\Omega\sin i, \cos i)$ dengan norma tepat $\|\hat{h}\| = 1$ [@curtis2020_orbital].

## 5. Penjelasan Gravitasi, Resonansi, dan Aplikasi Sipil

Pengukuran laser Bulan (*Lunar Laser Ranging*) menunjukkan secara empiris bahwa Bulan perlahan menjauh dari Bumi sekitar 3,8 cm/tahun akibat perpindahan momentum sudut pasang surut [@ilrs_lunar_2026]. Di sistem Jupiter, Io, Europa, dan Ganymede terkunci dalam **resonansi Laplace 4:2:1** yang memenuhi $n_{\mathrm{Io}} - 3n_{\mathrm{Eu}} + 2n_{\mathrm{Ga}} \approx 0$ hingga ketelitian sekitar $10^{-7}$ [@murray1999_ssd; @nasa_jovian_sats_2023].

Secara deskriptif, program sipil seperti **Landsat** (rekaman kontinu sejak 1972), **NASA Earthdata**, dan konstelasi **ESA Copernicus Sentinel** memantau perubahan iklim, hutan, lautan, kualitas udara, dan bencana alam [@nasa_earthdata_2026; @esa_copernicus_2026], sementara teleskop **Hubble** (orbit Bumi rendah) dan **James Webb** (orbit Matahari ~1,5 juta km dari Bumi) mengamati alam semesta tanpa gangguan atmosfer [@nasa_hubble_2026; @nasa_webb_2026]. Sementara itu, satelit mati, badan roket bekas, dan pecahan tumbukan menimbulkan risiko tumbukan berantai (**sindrom Kessler** [@kessler1978_debris]). Laporan Lingkungan Antariksa ESA 2026 mencatat lebih dari 300 peluncuran dan lebih dari 4.000 muatan baru pada 2025, dengan estimasi model MASTER Februari 2026 (DISCOSweb) sekitar 11.300 satelit aktif, 1,5 juta fragmen berukuran 1–10 cm, dan 230 juta fragmen 1 mm–1 cm [@esa2026_space_env]. Pedoman IADC menekankan pasivasi dan pembersihan pascamisi demi keberlanjutan orbit [@iadc2025_mitigation].

## 6. Analogi dengan Batasan yang Jelas

Dua pelari di lintasan stadion melingkar menggambarkan periode sinodik: pelari di jalur dalam menyalip pelari di jalur luar secara berkala. **Batasan analogi:** Pelari di lintasan datar tidak mengalami kemiringan bidang 3D (inklinasi), gaya pasang surut, ataupun saling tarik gravitasi antarbulan seperti resonansi Galilea.

## 7. Penjelasan Persamaan

1. Skala Kepler: $T_2/T_1 = (a_2/a_1)^{3/2}$ dan kebalikannya $a_2/a_1 = (T_2/T_1)^{2/3}$.
2. Periode sinodik: $1/T_{\mathrm{syn}} = 1/T_{\mathrm{in}} - 1/T_{\mathrm{out}} \implies T_{\mathrm{syn}} = (T_{\mathrm{in}}T_{\mathrm{out}})/(T_{\mathrm{out}} - T_{\mathrm{in}})$.
3. Residu resonansi Laplace ternormalisasi: $\Delta_{\mathrm{Laplace}} = (n_1 - 3n_2 + 2n_3)/n_1$.

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Skala Periode Bulan Sintetis:** Untuk dua bulan alami di sekitar planet yang sama dengan $a_1 = 1{,}0$ dan $a_2 = 4{,}0$, diperoleh $T_2/T_1 = (4{,}0 / 1{,}0)^{3/2} = 4\sqrt{4} = 8{,}0$.
2. **Cek Resonansi Laplace Io–Europa–Ganymede:** Menggunakan periode teramati NASA NSSDCA (1,769138; 3,551181; dan 7,154553 hari) [@nasa_jovian_sats_2023], rasio $T_2/T_1 \approx 2{,}0073$ menyimpang 0,36% dari 2:1, namun $\Delta_{\mathrm{Laplace}} = 1 - 3(T_1/T_2) + 2(T_1/T_3) \approx -1{,}41 \times 10^{-7}$—hampir tepat nol.
3. **Periode Sinodik:** Untuk dua benda sebidang searah dengan $T_{\mathrm{in}} = 2{,}0$ dan $T_{\mathrm{out}} = 6{,}0$, $T_{\mathrm{syn}} = (2 \times 6)/(6 - 2) = 12/4 = 3{,}0$ satuan waktu.

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Gerak satelit menghubungkan astronomi tata surya (dinamika bulan alami dan pasang surut) dengan penginderaan jauh Ilmu Bumi untuk memantau iklim, atmosfer, dan lautan secara global [@openstax_astronomy2e_2022; @esa_copernicus_2026].

## 10. Kesalahan Pemahaman Umum

Kesalahan umum adalah mengira Bulan tidak berotasi karena selalu menampilkan sisi yang sama ke Bumi—padahal Bulan berotasi tepat satu kali tiap satu orbit (655,720 jam = 27,3217 hari) [@nasa_moon_factsheet_2024]—serta menganggap ruang orbit dekat Bumi terlalu luas untuk menjadi padat padahal ketinggian strategis orbit rendah dan geostasioner merupakan sumber daya terbatas [@esa2026_space_env].

## 11. Latihan Konseptual

1. Mengapa periode sinodik fase Bulan (~29,53 hari) lebih lama daripada periode orbit siderisnya (~27,32 hari)?
2. Jelaskan mengapa pecahan sampah antariksa berukuran 1–10 cm dinilai sangat berisiko dalam laporan lingkungan antariksa.

## 12. Latihan Numerik (Sistem Alami / Ternormalisasi)

1. Jika rasio periode dua bulan alami di sekitar planet yang sama adalah $T_2/T_1 = 8{,}0$, hitung rasio sumbu semimayor $a_2/a_1$.
2. Klasifikasikan orbit dengan inklinasi 90° dan 120°, serta tentukan vektor normal satuan $\hat{h}$ untuk inklinasi 0°.

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Selama Bulan menyelesaikan satu revolusi terhadap bintang jauh (27,32 hari), Bumi juga bergerak mengelilingi Matahari, sehingga Bulan perlu ~2,21 hari tambahan agar kembali sejajar dengan garis Bumi–Matahari [@openstax_astronomy2e_2022].
2. **Konseptual 2:** Fragmen 1–10 cm umumnya terlalu kecil untuk dilacak rutin dalam katalog, namun berenergi kinetik cukup besar untuk menyebabkan kerusakan katastrofik jika menumbuk satelit aktif [@esa2026_space_env].
3. **Numerik 1:** $a_2/a_1 = 8^{2/3} = 4{,}0$.
4. **Numerik 2:** 90°: orbit polar; 120°: orbit *retrograde* miring; untuk 0°, $\hat{h} = (0, 0, 1)$ untuk setiap nilai $\Omega$.

## 14. Batasan Model

Model sederhana mengabaikan perturbasi antarbulan, kepepatan $J_2$, hambatan atmosfer atas, dan tekanan radiasi Matahari. Modul ini **tidak** membuat pelacak satelit waktu nyata, propagator efemeris operasional, jejak darat (*ground track*), penghindaran tabrakan, intersepsi, maupun sistem pemanduan dan navigasi wahana antariksa.

## 15. Kesimpulan

Gerak satelit memadukan geometri bidang orbit 3D, hukum skala Kepler, evolusi pasang surut, dan resonansi benda langit dengan literasi ilmiah mengenai manfaat sipil pengamatan Bumi, astronomi antariksa, dan keberlanjutan lingkungan orbit.
