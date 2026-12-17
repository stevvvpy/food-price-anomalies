# Data
1. Data untuk [Data indikator](data/indikator.csv) diambil dari [indikator link](https://data.badanpangan.go.id/datasetpublications/lxy/indikator-anomali-harga-pangan-strategis-oktober-2026), Nantinya akan digunakan untuk validasi perhitungan
2. Data untuk [Harga januari 2021 hingga Januari 2026](data/price1.csv) diambil dari [Harga rata-rata bulanan](https://data.badanpangan.go.id/datasetpublications/ene/rata-rata-harga-pangan-bulanan-konsumen-nasional). Nantinya akan digunakan untuk perhitungan CXGR yang nantinya akan dilakukan validasi status dengan [Data indikator](data/indikator.csv)
3. Data untuk Februari 2026 hingga Oktober 2026 akan diambil melalui scraping dari [Link harga perdagangan](https://sp2kp.kemendag.go.id/).


Data tersebut nantinya akan dimasukkan ke kaggle untuk mempermudah melakukan load data.

# Visualisasi fitur
1. `Harga` (termasuk yang lag dan roll mean std): Visualisasi menunjukkan komoditas yang berbeda juga memiliki tingkat harga yang berbeda. Jadi perlu di lakukan transformasi logaritma lalu di standardisasi berdasarkan komoditasnya masing-masing. Intinya masalahnya adalah titik tengahnya tidak serupa, jadi perlu di lakukan transformasi logaritma dan standardisasi.
2. `CAGR` dan `CQGR` (termasuk yang lag): Visualisasi menunjukkan bahwa komoditas yang berbeda juga memiliki tingkat pertumbuhan yang berbeda. Akan tetapi, titik tengahnya lebih serupa dibandingkan dengan harga. Jadi perlu dilakukan standardisasi global saja.
3. `QIPA`, `AIPA`, dan `IFPA` (termasuk yang lag): Visualisasi menunjukkan bahwa komoditas yang berbeda memiliki standar deviasi yang berbeda. Jadi perlu dilakukan standardisasi global saja agar standar deviasi menjadi serupa.

## Poin utama

Fitur|Keterangan|Alasan
--|--|--|
Harga (lag, roll mean, roll std)|log 1p + standardisasi per komoditas|Skewness dan titik tengah yang berbeda
CAGR, CQGR (lag)|standardisasi global|Titik tengah yang lebih serupa, hanya standar deviasi berbeda
QIPA, AIPA, IFPA (lag)|standardisasi global|Titik tengah yang lebih serupa, hanya standar deviasi berbeda
CAGR, CQGR, IFPA (roll mean)|Standardisasi global|Titik tengah yang lebih serupa, hanya standar deviasi berbeda
CAGR, CQGR, IFPA (roll std)|log 1p + standardisasi global|Skewness jadi perlu di log transform. Lalu di standardisasi global (bukan per komoditas karena model perlu tau mana yang paling fluktuatif)
