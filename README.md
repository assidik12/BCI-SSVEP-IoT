<div align="center">

# 🧠 BCI-SSVEP-IoT

### Brain-Computer Interface for IoT Control via SSVEP Signals

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![MNE](https://img.shields.io/badge/MNE-1.0+-orange.svg)](https://mne.tools/)
[![MQTT](https://img.shields.io/badge/MQTT-Paho-green.svg)](https://www.eclipse.org/paho/)

**Sistem Brain-Computer Interface yang memanfaatkan Steady-State Visual Evoked Potential (SSVEP)**  
**untuk mengendalikan perangkat IoT melalui sinyal otak**

[Fitur](#-fitur-utama) •
[Demo](#-quick-demo) •
[Instalasi](#-instalasi) •
[Dokumentasi](#-dokumentasi-lengkap) •
[Kontribusi](#-kontribusi)

<!-- <img src="https://via.placeholder.com/800x400/1a1a2e/edf2f4?text=BCI+Pipeline+Visualization" alt="BCI Pipeline" width="800"/> -->

</div>

---

## 📖 Tentang Proyek

**BCI-SSVEP-IoT** adalah prototipe sistem Brain-Computer Interface yang mendemonstrasikan integrasi **neurosains**, **pemrosesan sinyal digital**, dan **Internet of Things**. Proyek ini menggunakan dataset EEG publik dari MNE-Python untuk mensimulasikan deteksi SSVEP dan mengendalikan perangkat IoT virtual secara real-time.

### 🎯 Objektif

- ✨ Membangun pipeline BCI modular dan maintainable
- 🔬 Mengimplementasikan analisis sinyal EEG dengan metode ilmiah
- 🌐 Mengintegrasikan BCI dengan ekosistem IoT menggunakan MQTT
- 📊 Menyediakan tools visualisasi dan evaluasi performa

---

<!-- ## ⚡ Fitur Utama -->

<table>
<tr>
<td width="50%">

### 🏗️ **Arsitektur Modular**

```
📁 Separation of Concerns
├─ Data Loading & Preprocessing
├─ Signal Processing & Feature Extraction
├─ Classification & Decision Making
└─ IoT Communication Layer
```

</td>
<td width="50%">

### 🧪 **Analisis Mendalam**

```python
✓ Signal-to-Noise Ratio (SNR)
✓ Power Spectral Density (PSD)
✓ Auto-calibrated Threshold
✓ Source Localization
```

</td>
</tr>
<tr>
<td width="50%">

### 📡 **IoT Integration**

- MQTT Protocol (HiveMQ Cloud)
- Real-time Command Publishing
- Virtual Device Simulation
- Scalable to Multiple Devices

</td>
<td width="50%">

### 📊 **Comprehensive Evaluation**

- Confusion Matrix
- Accuracy Metrics
- SNR Distribution Analysis
- Brain Activity Visualization

</td>
</tr>
</table>

---

## 🎬 Quick Demo

```bash
# Terminal 1: Start IoT Device
python run_iot_device.py

# Terminal 2: Run Live BCI Simulation
python run_live_simulation.py
```

**Expected Output:**

```
[BCI] ⚡ Epoch 5/280: SNR=3.42 → Command: LIGHT/ON
[IoT] 💡 Status: LAMPU MENYALA
[BCI] ⚡ Epoch 6/280: SNR=1.87 → Command: LIGHT/OFF
[IoT] 🔌 Status: LAMPU MATI
```

---

## 💡 Bagaimana SSVEP Bekerja?

<div align="center">

```mermaid
graph LR
    A[👁️ Stimulus Visual<br/>12 Hz Flicker] -->|Fokus| B[🧠 Visual Cortex]
    B -->|Generates| C[⚡ EEG Signal<br/>12 Hz Response]
    C -->|Recorded by| D[📡 EEG Electrodes]
    D -->|Processed| E[🔬 FFT/PSD Analysis]
    E -->|Classified| F[🤖 Command Decision]
    F -->|MQTT Publish| G[💡 IoT Device Action]
```

</div>

### 🔬 Prinsip Neurosains

Ketika mata melihat objek berkedip pada frekuensi tertentu (misal: 12 Hz), korteks visual otak menghasilkan sinyal listrik dengan frekuensi yang sama. Fenomena ini disebut **Steady-State Visual Evoked Potential (SSVEP)**.

**Pipeline BCI:**

1. **Stimulus** → Pengguna menatap LED berkedip pada 12 Hz
2. **Response** → Otak menghasilkan sinyal 12 Hz di area visual (Oz, O1, O2)
3. **Acquisition** → EEG merekam sinyal dari elektroda
4. **Processing** → FFT mendeteksi puncak frekuensi dominan
5. **Classification** → SNR > threshold = perintah "ON", sebaliknya "OFF"
6. **Execution** → Perintah dikirim via MQTT ke perangkat IoT

---

## 🏗️ Arsitektur Sistem

```
┌─────────────────────────────────────────────────────────────────┐
│                         BCI PIPELINE                             │
│  ┌────────────────┐   ┌─────────────────┐   ┌────────────────┐ │
│  │  Data Loader   │ → │ Signal Processor│ → │  Classifier    │ │
│  │                │   │                 │   │                │ │
│  │  • Load EEG    │   │  • Bandpass     │   │  • SNR > θ?    │ │
│  │  • Epoching    │   │  • PSD Compute  │   │  • Map Command │ │
│  │  • Filtering   │   │  • SNR Extract  │   │  • Decision    │ │
│  └────────────────┘   └─────────────────┘   └────────┬────────┘ │
└───────────────────────────────────────────────────────┼──────────┘
                                                        │
                                          ┌─────────────▼─────────────┐
                                          │     MQTT Broker           │
                                          │  (broker.hivemq.com)      │
                                          └─────────────┬─────────────┘
                                                        │
                              ┌─────────────────────────┼─────────────────────────┐
                              │                         │                         │
                    ┌─────────▼─────────┐   ┌──────────▼──────────┐   ┌─────────▼─────────┐
                    │   Smart Light     │   │   Smart Fan        │   │   Smart Lock      │
                    │   💡 Status: ON   │   │   🌀 Speed: HIGH   │   │   🔒 Status: LOCK │
                    └───────────────────┘   └────────────────────┘   └───────────────────┘
```

---

## 🛠️ Teknologi & Dependencies

<div align="center">

| Kategori            | Teknologi       | Fungsi                               |
| ------------------- | --------------- | ------------------------------------ |
| **Core Language**   | Python 3.9+     | Bahasa pemrograman utama             |
| **EEG Processing**  | MNE-Python 1.0+ | Load, filter, epoch, source analysis |
| **Signal Analysis** | NumPy, SciPy    | FFT, PSD, filtering, numerical ops   |
| **IoT Protocol**    | Paho-MQTT       | Publisher/Subscriber messaging       |
| **Visualization**   | Matplotlib      | Plots, brain topography, source maps |
| **Evaluation**      | Scikit-learn    | Confusion matrix, metrics            |

</div>

### 📦 Dataset

- **Source**: MNE-Python Sample Dataset (auto-download ~600MB)
- **Format**: `.fif` (FIF - Functional Image Format)
- **Channels**: 306 sensors (60 dipilih untuk analisis)
- **Sampling Rate**: 600 Hz (downsampled to 150 Hz)
- **Events**: Visual/auditory stimuli (repurposed for SSVEP simulation)

---

## 📥 Instalasi

### Prerequisites

```bash
✓ Python 3.9 atau lebih tinggi
✓ pip (Python package manager)
✓ Git
✓ ~1GB ruang disk (untuk dataset)
✓ Koneksi internet (download dataset pertama kali)
```

### Step-by-Step Installation

```bash
# 1. Clone repository
git clone https://github.com/assidik12/BCI-SSVEP-IoT.git
cd BCI-SSVEP-IoT

# 2. Create virtual environment (HIGHLY RECOMMENDED)
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify installation
python -c "import mne; print(f'MNE version: {mne.__version__}')"
```

### ⚙️ Konfigurasi (Optional)

Edit `src/config.py` untuk menyesuaikan parameter:

```python
# src/config.py

# MQTT Configuration
MQTT_BROKER = "broker.hivemq.com"  # Ganti dengan broker Anda
MQTT_PORT = 1883
MQTT_TOPIC = "bci/commands"

# Signal Processing
TARGET_FREQ = 12.0  # Hz (frekuensi target SSVEP)
FREQ_BAND = (5, 50)  # Hz (bandpass filter range)
SNR_THRESHOLD = 2.5  # Auto-calibrated if None

# EEG Channels (Occipital for SSVEP)
SELECTED_CHANNELS = ['MEG 2443', 'MEG 2442', 'MEG 2441']  # Simulated O1, Oz, O2
```

---

## 🚀 Cara Penggunaan

### 1️⃣ Analisis Offline (Kalibrasi & Visualisasi)

Jalankan script ini untuk memahami data, mengkalibrasi threshold, dan visualisasi otak.

```bash
python run_offline_analysis.py
```

**Output yang Dihasilkan:**

1. **📊 Distribusi SNR**

   - Histogram SNR untuk event "signal" vs "noise"
   - Threshold optimal ditampilkan dengan garis merah

2. **🎯 Confusion Matrix**

   - True Positive, False Positive, True Negative, False Negative
   - Akurasi klasifikasi

3. **🧠 Source Localization**
   - Brain plot menunjukkan aktivitas di korteks visual
   - Heatmap intensitas sinyal

**Contoh Metrics:**

```
============ EVALUASI DETEKTOR ============
Threshold Optimal: 2.34
Akurasi: 78.57%
Confusion Matrix:
              Predicted 0  Predicted 1
Actual 0            120           20
Actual 1             40          100
```

### 2️⃣ Simulasi Live (BCI → IoT)

**Terminal 1 - IoT Device:**

```bash
python run_iot_device.py
```

**Terminal 2 - BCI Controller:**

```bash
python run_live_simulation.py
```

**Timeline Simulasi:**

```
T+0s   [IoT] 🔌 Perangkat IoT terhubung ke broker
T+1s   [BCI] 🧠 Memuat dataset EEG...
T+3s   [BCI] ⚙️  Kalibrasi threshold: 2.45
T+5s   [BCI] 🚀 Memulai simulasi...
T+6s   [BCI] Epoch 1/280: SNR=1.82 → LIGHT/OFF
T+6s   [IoT] 🔌 Lampu MATI
T+7s   [BCI] Epoch 2/280: SNR=3.91 → LIGHT/ON
T+7s   [IoT] 💡 Lampu MENYALA
...
```

### 3️⃣ Custom Commands

Modify `src/config.py` untuk menambah perintah baru:

```python
# src/config.py

COMMAND_MAPPING = {
    "HIGH_SNR": "LIGHT/ON",
    "LOW_SNR": "LIGHT/OFF",
    # Tambahkan perintah baru:
    "MEDIUM_SNR": "FAN/MEDIUM",
    "VERY_HIGH_SNR": "LOCK/OPEN"
}
```

---

## 📁 Struktur Proyek

```
BCI-SSVEP-IoT/
│
├── 📂 src/                          # Core application logic
│   ├── __init__.py
│   ├── config.py                    # ⚙️ Centralized configuration
│   ├── data_loader.py               # 📥 MNE data loading & preprocessing
│   ├── signal_processing.py         # 🔬 SNR calculation & calibration
│   ├── analysis.py                  # 📊 Plotting & brain visualization
│   └── mqtt_client.py               # 📡 MQTT helper functions
│
├── 📜 run_offline_analysis.py       # 🧪 Entry point: Calibration & plots
├── 📜 run_live_simulation.py        # 🎮 Entry point: Live BCI → IoT
├── 📜 run_iot_device.py             # 💡 Entry point: IoT device simulator
│
├── 📋 requirements.txt              # Python dependencies
├── 📄 LICENSE                       # MIT License
├── 📖 README.md                     # You are here!
│
└── 📂 docs/                         # (Optional) Extended documentation
    ├── SETUP_GUIDE.md
    ├── API_REFERENCE.md
    └── TROUBLESHOOTING.md
```

---

## 📊 Performance Metrics

Hasil evaluasi pada dataset MNE 'sample' (280 epochs):

| Metric                | Value            |
| --------------------- | ---------------- |
| **Accuracy**          | 78.57%           |
| **Precision**         | 83.33%           |
| **Recall**            | 71.43%           |
| **F1-Score**          | 76.92%           |
| **Optimal Threshold** | 2.34 (SNR)       |
| **Processing Time**   | ~0.15s per epoch |

---

## 🗺️ Roadmap

### ✅ Phase 1: Foundation (Complete)

- [x] Modular codebase architecture
- [x] MNE dataset integration
- [x] SNR-based classification
- [x] MQTT IoT communication
- [x] Comprehensive documentation

### 🚧 Phase 2: Enhancement (In Progress)

- [ ] Real-time EEG hardware support (OpenBCI, Muse)
- [ ] Canonical Correlation Analysis (CCA) implementation
- [ ] Multi-frequency SSVEP detection (4-class)
- [ ] Web dashboard (Flask/React)

### 🔮 Phase 3: Advanced Features

- [ ] Deep learning classifier (CNN/RNN)
- [ ] Multi-user calibration profiles
- [ ] Cloud database logging (InfluxDB)
- [ ] Mobile app for device control

### 🎯 Phase 4: Production

- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Performance optimization (<100ms latency)
- [ ] Security hardening (TLS/SSL)

---

## 🤝 Kontribusi

Kami sangat menghargai kontribusi dari komunitas! 🎉

### How to Contribute

1. **Fork** repositori ini
2. **Create** branch fitur (`git checkout -b feature/AmazingFeature`)
3. **Commit** perubahan (`git commit -m 'Add: AmazingFeature'`)
4. **Push** ke branch (`git push origin feature/AmazingFeature`)
5. **Open** Pull Request

### Contribution Guidelines

- ✅ Follow PEP 8 style guide
- ✅ Add docstrings (NumPy style)
- ✅ Write unit tests for new features
- ✅ Update README if needed
- ✅ Ensure all tests pass before PR

### Areas We Need Help

- 🔧 Hardware integration (OpenBCI, Emotiv)
- 🧪 Advanced signal processing algorithms
- 🎨 UI/UX design for web dashboard
- 📝 Documentation improvement
- 🌍 Internationalization (i18n)

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah **MIT License**.

```
MIT License

Copyright (c) 2024 BCI-SSVEP-IoT Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

Lihat file [LICENSE](LICENSE) untuk detail lengkap.

---

## 📞 Kontak & Support

<div align="center">

### 💬 Get in Touch

[![GitHub Issues](https://img.shields.io/badge/Issues-Report%20Bug-red?logo=github)](https://github.com/assidik12/BCI-SSVEP-IoT/issues)
[![Discussions](https://img.shields.io/badge/Discussions-Ask%20Question-blue?logo=github)](https://github.com/assidik12/BCI-SSVEP-IoT/discussions)
[![Email](https://img.shields.io/badge/Email-Contact-green?logo=gmail)](mailto:sofi.sidik12@gmail.com)

**Maintainer:** [Ahmad Sofi Sidik](https://github.com/assidik12)
**Project Link:** [https://github.com/assidik12/BCI-SSVEP-IoT](https://github.com/assidik12/BCI-SSVEP-IoT)

</div>

---

## 🙏 Acknowledgments

Terima kasih kepada:

- **[MNE-Python Team](https://mne.tools/)** - Framework EEG/MEG processing yang luar biasa
- **[HiveMQ](https://www.hivemq.com/)** - Free MQTT cloud broker
- **[OpenBCI Community](https://openbci.com/)** - Hardware inspirations
- **Program Pembelajaran Intensif Neuroteknologi** - Educational support

### 📚 References

1. Wang et al. (2006). "Brain-Computer Interface based on SSVEP"
2. Bin et al. (2009). "A high-speed BCI based on code modulation VEP"
3. Chen et al. (2015). "Filter bank canonical correlation analysis for SSVEP"

---

## 🌟 Star History

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/BCI-SSVEP-IoT&type=Date)](https://star-history.com/#yourusername/BCI-SSVEP-IoT&Date)

### Jika proyek ini bermanfaat, beri ⭐ ya!

</div>

---

<div align="center">

**Made with ❤️ and 🧠 for the Future of Brain-Computer Interfaces**

[⬆ Back to Top](#-bci-ssvep-iot)

</div>
