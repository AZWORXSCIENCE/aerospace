# Mekanika Orbit (`aerospace.fundamentals.orbital-mechanics`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Memahami konsep gerak orbit alami melalui masalah dua benda Newton dan gaya sentral.
2. Menjelaskan geometri orbit lingkaran dan elips (sumbu semimayor $a$, eksentrisitas $e$, periapsis, apoapsis, periode $T$).
3. Menghubungkan Hukum I, II, dan III Kepler dengan kekekalan momentum sudut dan kekekalan energi mekanik.
4. Melakukan perhitungan geometri orbit, kecepatan vis-viva, dan periode menggunakan parameter benda langit alami atau ternormalisasi.
5. Menjelaskan batasan pendekatan dua benda Newton, termasuk perturbasi gravitasi dan relativitas umum.

## 2. Penjelasan Intuitif

Mengapa Bulan tidak jatuh menabrak Bumi, dan mengapa Bumi tidak terlempar menjauhi Matahari? Benda yang mengorbit sebenarnya terus-menerus jatuh bebas ke arah benda pusatnya karena gravitasi, tetapi kelajuan tangensialnya cukup besar sehingga lintasannya terus melengkung mengelilingi benda pusat tanpa pernah menumbuknya [@openstax_up1_2016; @openstax_astronomy2e_2022].

## 3. Definisi Istilah Kedirgantaraan

- **Gaya Sentral:** Gaya yang selalu bekerja sepanjang garis penghubung pusat kedua massa dan besarnya hanya bergantung pada jarak $r$.
- **Parameter Gravitasi ($\mu$):** $\mu = G(m_1 + m_2)$ bersatuan m³ s⁻²; nilai nominal astronomi seperti $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3{,}986004 \times 10^{14}$ m³ s⁻² diketahui jauh lebih presisi daripada $G$ atau $M$ secara terpisah [@iau2015_resb3; @mohr2025_codata2022].
- **Sumbu Semimayor ($a$):** Setengah sumbu panjang elips orbit; menentukan energi total dan periode orbit.
- **Eksentrisitas ($e$):** Ukuran kelonjongan elips ($0 \le e < 1$ untuk orbit terikat; $e = 0$ adalah lingkaran sempurna).
- **Periapsis ($r_p$) & Apoapsis ($r_a$):** Jarak terdekat dan terjauh dari titik fokus tempat benda pusat berada ($r_p = a(1-e)$, $r_a = a(1+e)$).
- **Anomali Sejati ($\nu$):** Sudut posisi benda pada bidang orbit diukur dari arah periapsis (rad).

## 4. Dasar Fisika dan Matematika

Hukum gravitasi universal Newton menghasilkan persamaan gerak relatif dua benda $\ddot{\vec{r}} = -(\mu/r^3)\vec{r}$ [@curtis2020_orbital; @taylor2005_mechanics]. Karena torsi gaya sentral nol, momentum sudut spesifik $\vec{h} = \vec{r}\times\vec{v}$ selalu konstan sehingga orbit alami berada dalam satu bidang datar tetap. Energi mekanik spesifik $\varepsilon = \frac{1}{2}v^2 - \mu/r = -\mu/(2a)$ bernilai negatif bagi seluruh orbit terikat tertutup (`physics.mechanics.energy-conservation`).

## 5. Penjelasan Gravitasi dan Hukum Kepler

1. **Hukum I Kepler:** Setiap orbit terikat dua benda berbentuk elips $r(\nu) = a(1-e^2)/(1+e\cos\nu)$ dengan benda pusat di salah satu fokus [@murray1999_ssd].
2. **Hukum II Kepler:** Vektor jari-jari menyapu luas yang sama dalam selang waktu yang sama ($dA/dt = h/2 = \mathrm{konstan}$), akibat langsung kekekalan momentum sudut—benda bergerak paling cepat di periapsis dan paling lambat di apoapsis.
3. **Hukum III Kepler:** Kuadrat periode berbanding lurus dengan pangkat tiga sumbu semimayor, $T = 2\pi\sqrt{a^3/\mu}$, tidak bergantung pada eksentrisitas $e$ [@curtis2020_orbital].

## 6. Analogi dengan Batasan yang Jelas

Seperti penari seluncur es yang menarik lengannya mendekati sumbu putar sehingga putarannya makin cepat demi kekekalan momentum sudut, planet mempercepat lajunya saat mendekati Matahari di perihelion. **Batasan analogi:** Gravitasi bekerja tanpa kontak fisik dengan hukum kuadrat terbalik ($1/r^2$), dan orbit elips terus mempertukarkan energi kinetik dengan energi potensial gravitasi negatif.

## 7. Penjelasan Persamaan

1. Jarak apsis dan geometri elips: $r_p = a(1-e)$, $r_a = a(1+e)$, $b = a\sqrt{1-e^2}$, $p = a(1-e^2)$.
2. Persamaan vis-viva (kelajuan orbit): $v = \sqrt{\mu(2/r - 1/a)}$ (pada lingkaran $r = a$, $v = \sqrt{\mu/a}$).
3. Energi spesifik, momentum sudut spesifik, dan periode: $\varepsilon = -\mu/(2a)$, $h = \sqrt{\mu a(1-e^2)}$, dan $T = 2\pi\sqrt{a^3/\mu}$.

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Sistem Benda Langit Ternormalisasi:** Untuk planet hipotetis dengan $a = 5{,}0$, $e = 0{,}6$, dan $\mu = 10{,}0$, diperoleh $r_p = 5(0{,}4) = 2{,}0$, $r_a = 5(1{,}6) = 8{,}0$ (cek $r_p + r_a = 10{,}0 = 2a$), dan $b = 5\sqrt{1 - 0{,}36} = 4{,}0$. Kelajuan vis-viva adalah $v_p = \sqrt{10(2/2 - 1/5)} = \sqrt{8} \approx 2{,}8284$ dan $v_a = \sqrt{10(2/8 - 1/5)} = \sqrt{0{,}5} \approx 0{,}7071$. Kedua apsis memberi energi identik $\varepsilon = -1{,}0$ dan momentum sudut identik $h = 4\sqrt{2} \approx 5{,}6569$.
2. **Hukum III Kepler (Satuan AU & Tahun):** Dengan $\mu = 4\pi^2$ AU³ thn⁻² untuk benda bermassa kecil mengelilingi Matahari, objek dengan $a = 4{,}0$ AU memiliki periode $T = \sqrt{4^3} = \sqrt{64} = 8{,}0$ tahun.

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Orbit Bumi mengelilingi Matahari (149,598 × 10⁶ km, $e = 0{,}0167$, periode sideris 365,256 hari [@nasa_earth_factsheet_2024]) dan Bulan mengelilingi Bumi (384.400 km, 27,3217 hari [@nasa_moon_factsheet_2024]) mengilustrasikan hukum Kepler sekaligus memperlihatkan peran perturbasi Matahari dan relativitas umum (seperti anomali presesi perihelion Merkurius sekitar 43 detik busur per abad [@openstax_astronomy2e_2022]).

## 10. Kesalahan Pemahaman Umum

Benda di orbit tidak berada dalam keadaan "tanpa gravitasi"—gravitasi justru gaya sentral yang menahannya tetap mengorbit [@openstax_up1_2016]. Selain itu, dua orbit elips berbeda kelonjongan tetapi memiliki sumbu semimayor $a$ dan parameter $\mu$ sama tetap memiliki periode orbit $T$ yang identik.

## 11. Latihan Konseptual

1. Mengapa orbit dua benda ideal selalu terletak pada satu bidang datar tetap?
2. Mengapa periode dua benda Bulan–Bumi ideal (~27,285 hari) sedikit berbeda dari periode sideris teramati (27,3217 hari)?

## 12. Latihan Numerik (Sistem Benda Langit Hipotetis)

1. Untuk orbit lingkaran ternormalisasi $a = 4{,}0$, $e = 0$, $\mu = 16{,}0$, hitung kecepatan orbit $v$ dan periode $T$.
2. Untuk elips dengan $a = 2{,}0$ dan $e = 0{,}25$, hitung $r_p$, $r_a$, dan periksa $r_p + r_a = 2a$.

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Karena gaya gravitasi bersifat sentral ($\vec{r}\times\vec{F} = \vec{0}$), arah vektor momentum sudut spesifik $\vec{h} = \vec{r}\times\vec{v}$ tetap sehingga $\vec{r}$ selalu tegak lurus $\vec{h}$ pada bidang tetap [@taylor2005_mechanics].
2. **Konseptual 2:** Tarikan gravitasi Matahari (perturbasi benda ketiga) serta ketidakbulatan Bumi sedikit memodifikasi gerak Bulan dari model dua benda terisolasi [@murray1999_ssd].
3. **Numerik 1:** $v = \sqrt{\mu/a} = \sqrt{16/4} = 2{,}0$; $T = 2\pi\sqrt{4^3/16} = 4\pi \approx 12{,}5664$.
4. **Numerik 2:** $r_p = 2(0{,}75) = 1{,}5$; $r_a = 2(1{,}25) = 2{,}5$; $r_p + r_a = 4{,}0 = 2(2{,}0)$.

## 14. Batasan Model

Model dua benda Newton mengabaikan perturbasi benda banyak ($N$-body), kepepatan planet, pasang surut, hambatan atmosfer, dan relativitas umum. Modul ini khusus gerak benda langit alami dan **tidak** mencakup lintasan peluncuran roket, perencanaan transfer atau manuver wahana antariksa, navigasi, pemanduan, atau kalkulasi misi operasional.

## 15. Kesimpulan

Mekanika orbit dua benda menurunkan Hukum Kepler langsung dari hukum gravitasi Newton dan hukum kekekalan mekanika, menjadi landasan teoretis utama untuk mempelajari dinamika satelit pada konsep berikutnya (`aerospace.fundamentals.satellite-motion`).
