# Gaya-Gaya Penerbangan (`aerospace.fundamentals.flight-forces`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Mendefinisikan gaya angkat (*lift*), berat (*weight*), gaya hambat (*drag*), dan gaya dorong (*thrust*) secara konseptual.
2. Membedakan gaya aerodinamika (kontak fluida) dari gaya gravitasi serta membedakan massa dari berat.
3. Menerapkan penjumlahan vektor dua dimensi (`math.geometry.vectors-2d`) pada besaran gaya tak berdimensi untuk membedakan kesetimbangan dan gerak dipercepat.
4. Menjelaskan batasan diagram empat gaya dibandingkan dinamika penerbangan tiga dimensi nyata.

## 2. Penjelasan Intuitif

Ketika sebuah benda meluncur di udara, empat interaksi utama sering dibayangkan seperti permainan tarik tambang pada dua arah saling tegak lurus: vertikal (gaya angkat melawan berat) dan horizontal (gaya dorong melawan gaya hambat). Jika kedua pasangan ini sama besar dan berlawanan arah, benda tidak berhenti—melainkan terus bergerak lurus pada kecepatan tetap sesuai Hukum I Newton [@nasa_grc_bga_2024].

## 3. Definisi Istilah Kedirgantaraan

- **Gaya Angkat (*Lift*, $\vec{L}$):** Komponen gaya aerodinamika yang tegak lurus terhadap arah aliran udara relatif [@nasa_grc_bga_2024].
- **Berat (*Weight*, $\vec{W}$):** Gaya gravitasi Bumi pada massa benda ($W = mg$), selalu mengarah ke pusat Bumi [@openstax_up1_2016].
- **Gaya Hambat (*Drag*, $\vec{D}$):** Komponen gaya aerodinamika yang sejajar dan berlawanan arah dengan gerak relatif terhadap udara.
- **Gaya Dorong (*Thrust*, $\vec{T}$):** Konsep deskriptif gaya reaksi mekanis yang mengarah maju untuk melawan gaya hambat.
- **Gaya Resultan ($\vec{F}_{\mathrm{net}}$):** Jumlah vektor seluruh gaya eksternal yang bekerja pada sistem.

## 4. Dasar Fisika dan Matematika

Gaya adalah besaran vektor dengan besar dan arah (satuan SI newton, N = kg m s⁻²) [@bipm2026_si_brochure]. Massa ($m$, dalam kg) menyatakan ukuran inersia benda, sedangkan berat ($W = mg$, dalam N) bergantung pada percepatan gravitasi setempat. Hukum II Newton menyatakan $\vec{F}_{\mathrm{net}} = m\vec{a}$ [@taylor2005_mechanics].

## 5. Penjelasan Gaya dan Keseimbangan

Gaya angkat dan gaya hambat memerlukan medium udara (`aerospace.fundamentals.aerodynamics`), sedangkan berat bekerja bahkan di ruang hampa [@nasa_grc_bga_2024]. Dalam konvensi koordinat 2D ideal, sumbu $+x$ mengarah maju (berlawanan aliran udara relatif datar) dan $+y$ mengarah vertikal ke atas. Pada kesetimbangan translasi ideal, $T^* = D^*$ dan $L^* = W^*$ sehingga percepatan nol (kecepatan konstan). Perubahan kerapatan udara, arah angin, atau kelajuan relatif secara kualitatif mengubah gaya angkat dan gaya hambat sehingga mengganggu keseimbangan sebelumnya [@faa2023_phak].

## 6. Analogi dengan Batasan yang Jelas

Bayangkan balok di atas permukaan licin yang ditarik empat tali ke kanan ($+x$), kiri ($-x$), atas ($+y$), dan bawah ($-y$). Bila tarikan berlawanan sama besar, kecepatan balok tetap konstan. **Batasan analogi:** Pada benda terbang nyata, gaya tersebar di seluruh permukaan dan pusat tekanan tidak selalu berimpit dengan pusat gravitasi sehingga timbul momen putar (torsi) yang absen pada model titik massa.

## 7. Penjelasan Persamaan

Dalam simbol tak berdimensi (ditandai bintang $*$):
1. Resultan 2D sejajar sumbu: $\vec{F}_{\mathrm{net}}^* = (T^* - D^*)\hat{i} + (L^* - W^*)\hat{j}$ dengan besar $\|\vec{F}_{\mathrm{net}}^*\| = \sqrt{(F_x^*)^2 + (F_y^*)^2}$.
2. Percepatan translasi abstrak: $\vec{a}^* = \vec{F}_{\mathrm{net}}^* / m^*$ ($m^* > 0$).
3. Penguraian komponen vektor bersudut $\theta$ dari $+x$: $F_x^* = F^*\cos\theta$ dan $F_y^* = F^*\sin\theta$.

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Keseimbangan Ideal:** Untuk $L^* = 1{,}0$, $W^* = 1{,}0$, $D^* = 0{,}2$, dan $T^* = 0{,}2$, diperoleh $F_x^* = 0{,}0$ dan $F_y^* = 0{,}0$ (resultan nol $\implies$ kesetimbangan translasi).
2. **Gaya Tak Seimbang:** Untuk $L^* = 0{,}8$, $W^* = 1{,}0$, $D^* = 0{,}2$, $T^* = 0{,}5$, dan $m^* = 1{,}0$, diperoleh $F_x^* = +0{,}3$ (percepatan ke depan), $F_y^* = -0{,}2$ (percepatan ke bawah), dan $\|\vec{F}_{\mathrm{net}}^*\| = \sqrt{0{,}3^2 + (-0{,}2)^2} = \sqrt{0{,}13} \approx 0{,}3606$.
3. **Penguraian Komponen Vektor:** Untuk $F^* = 2{,}0$ pada sudut 60°, $F_x^* = 2{,}0\cos 60^\circ = 1{,}0$ dan $F_y^* = 2{,}0\sin 60^\circ = \sqrt{3} \approx 1{,}7321$.

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Pembedaan massa dan berat sangat penting dalam astronomi karena benda bermassa identik memiliki berat berbeda di Bumi dan di Bulan akibat perbedaan gravitasi. Di Bumi, variasi angin dan kerapatan atmosfer secara langsung mengubah besar dan arah vektor gaya aerodinamika.

## 10. Kesalahan Pemahaman Umum

Kesalahan yang sering terjadi meliputi mengira gaya dorong harus lebih besar daripada gaya hambat agar benda tetap melaju—padahal kecepatan tetap terjadi saat $T = D$ [@nasa_grc_bga_2024]—serta mengira gaya angkat selalu vertikal terhadap tanah padahal gaya angkat selalu tegak lurus aliran udara relatif [@faa2023_phak].

## 11. Latihan Konseptual

1. Mengapa pesawat layang (*glider*) tanpa mesin ($T = 0$) tetap dapat meluncur stabil di udara?
2. Sebutkan dua aspek fisik penting yang diabaikan oleh diagram empat gaya sederhana.

## 12. Latihan Numerik (Abstrak Tak Berdimensi)

1. Hitung $(F_x^*, F_y^*)$ dan percepatan $(a_x^*, a_y^*)$ untuk $L^* = 1{,}2$, $W^* = 1{,}0$, $D^* = 0{,}5$, $T^* = 0{,}3$, dan $m^* = 2{,}0$.
2. Sebuah vektor gaya abstrak memiliki komponen $F_x^* = 3{,}0$ dan $F_y^* = -4{,}0$. Hitung besarnya $\|\vec{F}^*\|$.

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Pada lintasan meluncur menurun ringan, komponen berat yang sejajar lintasan mengimbangi gaya hambat sementara gaya angkat mengimbangi komponen berat tegak lurus lintasan [@nasa_grc_bga_2024].
2. **Konseptual 2:** Diagram empat gaya mengabaikan momen rotasi (angguk, guling, geleng) akibat tidak berimpitnya pusat tekanan dan pusat gravitasi, serta mengabaikan interaksi tiga dimensi dan embusan angin tak tunak [@nelson1998_stability].
3. **Numerik 1:** $F_x^* = 0{,}3 - 0{,}5 = -0{,}2$, $F_y^* = 1{,}2 - 1{,}0 = +0{,}2$; percepatan $a_x^* = -0{,}1$, $a_y^* = +0{,}1$.
4. **Numerik 2:** $\|\vec{F}^*\| = \sqrt{3^2 + (-4)^2} = \sqrt{25} = 5{,}0$.

## 14. Batasan Model

Seluruh nilai numerik pada modul ini adalah simbol vektor tak berdimensi untuk literasi sains dasar. Modul ini **tidak** menghitung kebutuhan gaya dorong nyata, kecepatan *stall*, jarak lepas landas/mendarat, faktor beban, atau spesifikasi sistem propulsi.

## 15. Kesimpulan

Diagram empat gaya menerjemahkan aerodinamika dan gravitasi ke dalam penjumlahan vektor Hukum Newton, sekaligus menyiapkan landasan bagi keseimbangan rotasi dan kestabilan pada konsep berikutnya (`aerospace.fundamentals.flight-stability`).
