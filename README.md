# BCI-SSVEP-IoT: Pengendalian Perangkat IoT dengan Sinyal Otak

## Konsep Inti

Sistem ini bekerja dengan mendeteksi frekuensi sinyal otak yang dihasilkan di korteks visual ketika pengguna fokus pada sebuah stimulus visual yang berkedip. Setiap frekuensi yang berbeda dipetakan ke sebuah perintah spesifik (misalnya, 'NYALAKAN LAMPU'), yang kemudian dikirim ke perangkat IoT.

- Neurosains: Memanfaatkan respons resonansi otak terhadap stimulus visual (SSVEP).
- Pemrosesan Sinyal: Menggunakan analisis frekuensi (FFT/PSD) dan metrik Signal-to-Noise Ratio (SNR) untuk deteksi niat yang andal.
- AI/ML: Menggunakan pendekatan berbasis threshold yang dikalibrasi dari data untuk klasifikasi perintah.
- IoT & Jaringan: Menggunakan protokol MQTT yang ringan untuk komunikasi latensi rendah antara BCI dan perangkat.

## Arsitektur Sistem

![Arsitektur BCI-SSVEP-IoT](architecture.png)

Proyek ini mengikuti arsitektur modular yang memisahkan antara pemrosesan sinyal, logika aplikasi, dan perangkat akhir.

### 1. Stimulus Visual

Sebuah antarmuka (tidak termasuk dalam repo ini) menampilkan target berkedip.

### 2. Akuisisi EEG

Sinyal otak direkam (dalam proyek ini, disimulasikan dari dataset publik).

### 3. Pipeline BCI

Pipeline BCI terdiri dari:

- Memuat dan membersihkan data EEG.
- Menganalisis setiap potongan data (epoch).
- Menghitung SNR untuk setiap frekuensi target.
- Mengklasifikasikan perintah berdasarkan SNR tertinggi.
- Mempublikasikan perintah ke Broker MQTT.

### 4. Broker MQTT

Broker MQTT bertindak sebagai pusat pesan di cloud (misalnya, HiveMQ).

### 5. Perangkat IoT

Perangkat IoT berlangganan (subscribe) ke topik perintah dan menerima perintah untuk melakukan aksi (misalnya, menyalakan lampu virtual).

## Teknologi yang Digunakan

- Bahasa: Python 3.9+
- Analisis Sinyal: MNE-Python, NumPy, SciPy
- Komunikasi IoT: Paho-MQTT
- Visualisasi: Matplotlib

## Cara Menjalankan Proyek

### 1. Setup Lingkungan

Pastikan Anda memiliki Python terinstal. Disarankan menggunakan virtual environment.

### 2. Jalankan Perangkat IoT

Buka terminal pertama dan jalankan perangkat virtual. Biarkan ini berjalan.

python scripts/run_iot_device.py

Anda akan melihat output: [DEVICE] Mendengarkan perintah...

### 3. Jalankan Simulasi BCI

Buka terminal kedua dan jalankan skrip kontroler BCI.

python scripts/run_bci_simulation.py

Anda akan melihat output dari kontroler yang menganalisis data dan mengirim perintah. Di terminal pertama, Anda akan melihat perangkat IoT merespons perintah tersebut.

## Struktur Repositori

- /notebooks: Analisis eksplorasi dan pengembangan algoritma.
- /src: Kode sumber modular untuk pipeline BCI dan klien MQTT.
- /scripts: Skrip utama yang dapat dieksekusi untuk menjalankan aplikasi.
- requirements.txt: Daftar dependensi.

## Kontribusi & Lisensi

Proyek ini dibuat sebagai bagian dari program pembelajaran intensif di bidang Neuroteknologi. Dilisensikan di bawah MIT License.
