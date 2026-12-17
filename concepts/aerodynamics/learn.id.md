# Aerodinamika (`aerospace.fundamentals.aerodynamics`, v0.1.0)

## 1. Tujuan Pembelajaran

1. Memahami pengertian aerodinamika, fluida gas, medan aliran, dan garis arus (*streamline*).
2. Menjelaskan hukum kekekalan massa dan kekekalan momentum dalam aliran udara.
3. Membedakan aliran laminar, turbulen, viskositas, lapisan batas (*boundary layer*), dan separasi aliran.
4. Menjelaskan prinsip Bernoulli beserta syarat berlakunya serta meluruskan miskonsepsi waktu tempuh sama (*equal transit time*).
5. Menggunakan bilangan Reynolds dan bilangan Mach sebagai besaran tak berdimensi untuk mengklasifikasikan rezim aliran.

## 2. Penjelasan Intuitif

Saat Anda meletakkan telapak tangan di depan aliran udara kipas angin, udara mendorong tangan ke belakang (gaya hambat) dan—bila telapak dimiringkan sedikit—mendorong ke atas atau ke bawah (gaya angkat). Dalam fisika fluida, udara yang mengalir melewati benda diam menghasilkan interaksi fisik yang setara dengan benda yang bergerak melewati udara diam pada kecepatan relatif yang sama [@anderson2024_aerodynamics].

## 3. Definisi Istilah Kedirgantaraan

- **Aerodinamika:** Cabang fisika fluida yang mempelajari gerak gas (khususnya udara) dan gaya akibat gerak relatif antara gas dan benda padat [@anderson2024_aerodynamics].
- **Garis Arus (*Streamline*):** Kurva khayal yang garis singgungnya di setiap titik searah dengan vektor kecepatan fluida setempat [@nasa_grc_bga_2024].
- **Viskositas ($\mu$):** Kekentalan atau gesekan internal antar lapisan fluida yang saling bergeser (satuan Pa s).
- **Lapisan Batas (*Boundary Layer*):** Lapisan tipis di dekat permukaan benda tempat efek viskositas memperlambat kecepatan relatif udara hingga nol tepat di dinding [@prandtl1928_boundary_layer].
- **Separasi Aliran:** Terlepasnya lapisan batas dari permukaan benda akibat kenaikan tekanan melawan arah aliran, meninggalkan pusaran bertekanan rendah di belakang benda.
- **Gaya Angkat (*Lift*) & Gaya Hambat (*Drag*):** Komponen gaya aerodinamika yang masing-masing tegak lurus dan sejajar berlawanan dengan arah aliran relatif [@faa2023_phak].

## 4. Dasar Fisika dan Matematika

Aerodinamika bertumpu pada Hukum II Newton (`physics.mechanics.newtons-second-law`) pada fluida kontinu serta sifat atmosfer (`aerospace.fundamentals.atmosphere`). Seluruh gaya aerodinamika pada permukaan benda berasal hanya dari dua distribusi fisik: **tekanan normal** dan **tegangan geser viskos** [@anderson2024_aerodynamics].

## 5. Penjelasan Aerodinamika: Tekanan, Momentum, dan Rezim Aliran

Pada aliran tunak tak termampatkan, hukum kekekalan massa mengharuskan penyempitan tabung arus meningkatkan kelajuan fluida ($A_1 V_1 = A_2 V_2$) [@openstax_up1_2016]. Ketika permukaan miring membelokkan aliran udara ke bawah, garis arus yang melengkung menciptakan gradien tekanan (tekanan lebih rendah di sisi atas dibanding sisi bawah). Integrasi distribusi tekanan tersebut menghasilkan gaya angkat, dan secara bersamaan pembelokan momentum udara ke bawah menghasilkan reaksi gaya ke atas menurut Hukum II dan III Newton. Keduanya adalah cara pandang konsisten atas fenomena fisik yang sama—bukan dua gaya terpisah yang dijumlahkan [@nasa_grc_bga_2024; @babinsky2003_wings].

Eksperimen pipa Osborne Reynolds (1883) menunjukkan bahwa peralihan dari aliran halus (*laminar*) menuju bergolak (*turbulen*) bergantung pada rasio inersia terhadap viskositas, $\mathrm{Re} = \rho V L / \mu$ [@reynolds1883_sinuous]. Sementara itu, bilangan Mach $M = V / a$ membandingkan kelajuan aliran terhadap kelajuan bunyi setempat: untuk $M < 0{,}3$, variasi kerapatan udara kecil (<5%) sehingga pendekatan tak termampatkan sering memadai, sedangkan mendekati dan melampaui $M = 1$, efek kompresibilitas dan gelombang kejut menjadi dominan [@anderson2024_aerodynamics; @nasa_grc_bga_2024].

## 6. Analogi dengan Batasan yang Jelas

Air sungai yang melewati batu lonjong licin tetap menyatu halus di belakangnya (hambatan kecil), sedangkan di belakang batu tumpul terbentuk pusaran turbulen lebar (separasi aliran dan hambatan tekanan besar). **Batasan analogi:** Air sungai hampir tak termampatkan dan memiliki permukaan terbuka, sedangkan udara adalah gas termampatkan pada bilangan Mach tinggi yang melingkupi benda dalam tiga dimensi penuh.

## 7. Penjelasan Persamaan

1. **Kontinuitas 1D Tak Termampatkan:** $A_1 V_1 = A_2 V_2 \implies V_2 / V_1 = A_1 / A_2$.
2. **Persamaan Bernoulli Ideal:** $p + \frac{1}{2}\rho V^2 = p_t = \mathrm{konstan}$ (hanya sah sepanjang garis arus untuk aliran tunak, tak viskos, tak termampatkan, tanpa perubahan ketinggian/kalor berarti) [@nasa_grc_bga_2024].
3. **Koefisien Tekanan Ideal:** $C_p = 1 - (V/V_\infty)^2$. Pada titik stagnasi ($V = 0$), $C_p = +1$; saat aliran dipercepat ($V > V_\infty$), $C_p < 0$.
4. **Bilangan Tak Berdimensi:** $\mathrm{Re} = \rho V L / \mu$ dan $M = V / a$.

## 8. Contoh Perhitungan Edukatif Langkah demi Langkah

1. **Bilangan Reynolds Sintetis:** Untuk $\rho = 1{,}2$ kg m⁻³, $V = 10{,}0$ m s⁻¹, $L = 0{,}5$ m, dan $\mu = 2{,}0 \times 10^{-5}$ Pa s, diperoleh $\mathrm{Re} = (1{,}2 \times 10{,}0 \times 0{,}5) / (2{,}0 \times 10^{-5}) = 6{,}0 / 0{,}00002 = 300\,000$ (tak berdimensi).
2. **Koefisien Tekanan Bernoulli:** Jika kelajuan lokal pada garis arus ideal adalah $V/V_\infty = 1{,}5$, maka $C_p = 1 - (1{,}5)^2 = 1 - 2{,}25 = -1{,}25$ (tekanan statis lokal lebih rendah dari tekanan aliran bebas).
3. **Pengujian Miskonsepsi Waktu Tempuh Sama:** Misalkan lintasan atas 5% lebih panjang ($s_u/s_l = 1{,}05$), sedangkan pengamatan menunjukkan rasio kelajuan rata-rata $V_u/V_l = 1{,}40$. Rasio waktu tempuh $t_u/t_l = (s_u/s_l)/(V_u/V_l) = 1{,}05 / 1{,}40 = 0{,}75 < 1$: parsel udara di sisi atas tiba jauh lebih cepat di tepi belakang, menyangkal asumsi waktu tempuh sama [@babinsky2003_wings].

## 9. Hubungan dengan Astronomi dan Ilmu Bumi

Dinamika fluida atmosfer (arus jet, siklon, lapisan batas planet) dan meteor yang memasuki mesosfer tunduk pada hukum kekekalan fluida, viskositas, dan kompresibilitas yang sama. Sifat $\rho$, $\mu$, dan kelajuan bunyi $a$ berasal dari fisika atmosfer (`aerospace.fundamentals.atmosphere`).

## 10. Kesalahan Pemahaman Umum

Teori **waktu tempuh sama (*equal transit time*)** keliru karena tidak ada hukum fisika yang mewajibkan dua parsel udara yang terpisah di tepi depan bertemu kembali bersamaan di tepi belakang; visualisasi asap eksperimental dan analisis Babinsky (2003) menunjukkan secara eksperimental bahwa udara di sisi atas tiba lebih dulu, dan pelat datar miring tetap menghasilkan gaya angkat meski panjang atas dan bawah identik [@babinsky2003_wings; @nasa_grc_bga_2024]. Mempertentangkan penjelasan Bernoulli dan Newton juga keliru karena keduanya konsisten secara fisis dan tidak boleh dijumlahkan ganda [@nasa_grc_bga_2024].

## 11. Latihan Konseptual

1. Mengapa persamaan Bernoulli tak termampatkan tidak boleh diterapkan langsung di dalam lapisan batas viskos atau melintasi gelombang kejut?
2. Jelaskan mengapa pelat datar tipis yang dimiringkan tetap dapat menghasilkan gaya angkat padahal panjang permukaan atas dan bawahnya identik.
3. Apa makna fisis bilangan Reynolds yang sangat kecil dibanding sangat besar?

## 12. Latihan Numerik (Sintetis Tak Berdimensi)

1. Pada tabung arus tak termampatkan, jika rasio luas $A_1 / A_2 = 2{,}5$, berapa rasio kelajuan $V_2 / V_1$?
2. Hitung bilangan Mach untuk aliran dengan kelajuan 68 m s⁻¹ pada gas dengan kelajuan bunyi 340 m s⁻¹, lalu klasifikasikan rezim kompresibilitasnya.
3. Hitung koefisien tekanan ideal $C_p$ pada titik stagnasi ($V/V_\infty = 0$).

## 13. Jawaban dan Pembahasan

1. **Konseptual 1:** Persamaan Bernoulli ideal mengasumsikan aliran tak viskos dan tak termampatkan; di dalam lapisan batas gesekan mendisipasi energi mekanik, sedangkan melintasi gelombang kejut terjadi kompresi tak reversibel [@nasa_grc_bga_2024].
2. **Konseptual 2:** Kemiringan terhadap aliran membelokkan garis arus ke bawah dan menciptakan gradien tekanan melengkung (tekanan lebih rendah di atas dan lebih tinggi di bawah), menunjukkan bahwa pembelokan aliran—bukan perbedaan panjang lintasan—yang mendasari gaya angkat [@babinsky2003_wings].
3. **Konseptual 3:** $\mathrm{Re}$ kecil berarti gaya viskos dominan (aliran laminar halus); $\mathrm{Re}$ besar berarti gaya inersia dominan sehingga gangguan mudah berkembang menjadi turbulensi [@reynolds1883_sinuous].
4. **Numerik 1:** $V_2/V_1 = A_1/A_2 = 2{,}5$.
5. **Numerik 2:** $M = 68/340 = 0{,}20 < 0{,}3$ (rezim subsonik hampir tak termampatkan).
6. **Numerik 3:** $C_p = 1 - 0^2 = +1{,}0$.

## 14. Batasan Model

Model pengantar ini bersifat konseptual dan tidak mencakup desain airfoil, optimasi sayap, konstruksi terowongan angin, perhitungan kinerja pesawat operasional, atau rekayasa propulsi.

## 15. Kesimpulan

Aerodinamika menyatukan kekekalan massa, kekekalan momentum, viskositas lapisan batas, dan bilangan tak berdimensi ($\mathrm{Re}, M$) untuk menjelaskan perilaku aliran gas secara ilmiah dan bebas miskonsepsi.
