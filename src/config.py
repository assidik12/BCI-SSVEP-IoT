# src/config.py
"""
File Konfigurasi Pusat
Semua konstanta dan 'magic numbers' disimpan di sini.
"""

# --- Pengaturan MQTT ---
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_TOPIC_COMMANDS = "bci/commands"
BCI_CLIENT_ID = "BCI_Controller"
DEVICE_CLIENT_ID = "BCI_Device"

# --- Pengaturan BCI / SSVEP ---
TARGET_FREQ = 12.0  # Frekuensi SSVEP yang ditargetkan (dalam Hz)
FILTER_LOW = 5.0    # Frekuensi cut-off bawah untuk filter
FILTER_HIGH = 50.0  # Frekuensi cut-off atas untuk filter
EPOCH_TMIN = 0.5    # Waktu mulai epoch (detik setelah event)
EPOCH_TMAX = 4.0    # Waktu akhir epoch (detik setelah event)
EVENT_ID = {'auditory_left': 1, 'auditory_right': 2, 'ssvep_stim': 3}

# Channel EEG yang digunakan untuk analisis (Oksipital)
OCCIPITAL_CHANNELS = ['EEG 057', 'EEG 058', 'EEG 059', 'EEG 060']

# --- Pengaturan Analisis Sumber (Source Localization) ---
SOURCE_METHOD = "dSPM" # Metode inverse solution (e.g., "dSPM", "sLORETA")
SOURCE_SNR = 3.0       # Signal-to-Noise Ratio untuk inverse solution