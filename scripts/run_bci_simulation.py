# ===================================================
# Fase 1: Setup & Impor Library
# ===================================================
import mne
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import paho.mqtt.client as mqtt
import time

print("Library berhasil diimpor.")

# ===================================================
# Fase 2: Memuat Data & Fungsi Prediksi
# ===================================================
# Menggunakan dataset "sample" bawaan MNE
print("\nMencari dataset 'sample'...")
sample_data_folder = mne.datasets.sample.data_path()
raw_fname = sample_data_folder / 'MEG' / 'sample' / 'sample_audvis_raw.fif'
raw = mne.io.read_raw_fif(raw_fname, preload=True, verbose=False)

# Preprocessing
raw.pick_types(meg=False, eeg=True, stim=True, eog=False)
raw.filter(l_freq=5.0, h_freq=50.0, fir_design='firwin', verbose=False)

# ===================================================
# Fase 2: Epoching untuk TUGAS BARU
# ===================================================
event_id = {'auditory_left': 1, 'auditory_right': 2, 'ssvep_stim': 3}
TARGET_FREQ = 12.0  # Frekuensi SSVEP di event 3

tmin, tmax = 0.5, 4.0
epochs = mne.Epochs(raw, events=mne.find_events(raw, stim_channel='STI 014'),
                    event_id=event_id, tmin=tmin, tmax=tmax,
                    baseline=None, preload=True, verbose=False)

# Memilih channel oksipital yang relevan
occipital_channels = ['EEG 057', 'EEG 058', 'EEG 059', 'EEG 060']
# Pastikan channel ada di data (safeguard)
available = [ch for ch in occipital_channels if ch in epochs.ch_names]
if not available:
    raise RuntimeError(f"Tidak ada channel oksipital yang ditemukan dalam data: {occipital_channels}")
epochs.pick_channels(available)

print(f"\nData berhasil dipotong menjadi {len(epochs)} total epochs.")
print(f"Jumlah Epoch SSVEP: {len(epochs['ssvep_stim'])}")
print(f"Jumlah Epoch Auditori: {len(epochs['auditory_left', 'auditory_right'])}")


def predict_ssvep_snr(epoch_data, sfreq, target_freq):
    """Menganalisis satu epoch dan menghitung SNR di frekuensi target."""
    # psds shape: (n_channels, n_freqs)
    psds, freqs = mne.time_frequency.psd_array_welch(epoch_data, sfreq=sfreq, fmin=5, fmax=50, verbose=False)
    psds_mean = psds.mean(axis=0)  # rata-rata across channels

    signal_mask = (freqs >= target_freq - 0.5) & (freqs <= target_freq + 0.5)
    noise_mask = ((freqs >= target_freq - 1.5) & (freqs < target_freq - 0.6)) | \
                 ((freqs > target_freq + 0.6) & (freqs <= target_freq + 1.5))

    signal_power = psds_mean[signal_mask].mean() if np.any(signal_mask) else 0.0
    # small epsilon to avoid divis|ion by zero
    noise_power = psds_mean[noise_mask].mean() if np.any(noise_mask) else 1e-9

    # guard terhadap NaN atau zero
    if np.isnan(signal_power) or np.isnan(noise_power) or noise_power == 0:
        return 0.0
    return float(signal_power / noise_power)


# ===================================================
# Fase 3: ANALISIS & KALIBRASI - Menemukan Threshold Optimal
# ===================================================
print("\n--- Fase 3: Menganalisis Distribusi SNR untuk Kalibrasi ---")

all_epoch_data = epochs.get_data(copy=True)
true_labels = epochs.events[:, -1]
sfreq = epochs.info['sfreq']

snr_ssvep = []
snr_non_ssvep = []
all_snr_values = [] # Simpan semua SNR untuk digunakan nanti

for i in range(len(all_epoch_data)):
    snr_value = predict_ssvep_snr(all_epoch_data[i], sfreq, TARGET_FREQ)
    all_snr_values.append(snr_value)
    if true_labels[i] == 3:
        snr_ssvep.append(snr_value)
    else:
        snr_non_ssvep.append(snr_value)

# # Menentukan threshold optimal dari data
mean_snr_signal = np.mean(snr_ssvep)
mean_snr_noise = np.mean(snr_non_ssvep)

optimal_threshold = (mean_snr_signal + mean_snr_noise) / 2

print(f"Threshold optimal yang ditemukan dari data: {optimal_threshold:.4f}")

# Visualisasi distribusi (opsional, untuk verifikasi)
plt.figure(figsize=(10, 6))
plt.hist(snr_non_ssvep, bins=20, alpha=0.7, label='Bukan SSVEP (Noise)', color='gray')
plt.hist(snr_ssvep, bins=20, alpha=0.7, label='SSVEP (Sinyal)', color='skyblue')
plt.axvline(optimal_threshold, color='r', linestyle='--', label=f'Optimal Threshold ({optimal_threshold:.4f})')
plt.xlabel("Nilai SNR"); plt.ylabel("Jumlah Epoch"); plt.title("Distribusi SNR & Threshold Optimal")
plt.legend()
plt.show()

# ===================================================
# Fase 4: EVALUASI - Menguji Performa Threshold Optimal
# ===================================================
print(f"\n--- Fase 4: Mengevaluasi Performa dengan Threshold {optimal_threshold:.4f} ---")

# Buat prediksi menggunakan threshold yang baru ditemukan
predictions = [3 if snr > optimal_threshold else 1 for snr in all_snr_values]
true_labels_binary = [3 if label == 3 else 1 for label in true_labels]

# Tampilkan hasil evaluasi
accuracy = accuracy_score(true_labels_binary, predictions)
print(f"Akurasi Detektor dengan Threshold Optimal: {accuracy * 100:.2f}%")

cm = confusion_matrix(true_labels_binary, predictions)
labels_for_plot = ['Bukan SSVEP', 'SSVEP']
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels_for_plot)
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix (dengan Threshold Optimal)")
plt.show()


# ===================================================
# Fase 5: EKSEKUSI - Menjalankan Simulasi BCI-IoT
# ===================================================
def run_bci_simulation(snr_values, threshold):
    """Menjalankan simulasi BCI end-to-end dengan data SNR yang sudah dihitung."""

    # Setup MQTT Client
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "BCI_Controller_Final_Run")
    broker_address = "broker.hivemq.com"

    print("\n--- Fase 5: Menghubungkan ke Broker MQTT untuk Simulasi ---")
    try:
        client.connect(broker_address, 1883, 60)
        print("[CONTROLLER] Berhasil terhubung.")
    except Exception as e:
        print(f"[CONTROLLER] Gagal terhubung: {e}")
        return

    client.loop_start()
    print("\nMemulai simulasi BCI dalam 3 detik...")
    time.sleep(3)

    # Loop simulasi menggunakan nilai SNR yang sudah dihitung
    for i, snr_value in enumerate(snr_values):
        if snr_value > threshold:
            command = "LIGHT/ON"
        else:
            command = "LIGHT/OFF"

        print(f"[CONTROLLER] Epoch {i+1}: SNR={snr_value:.4f} -> Mengirim: {command}")
        client.publish("bci/commands", command)
        time.sleep(1) # Jeda antar perintah

    print("\n[CONTROLLER] Simulasi selesai.")
    client.loop_stop()
    client.disconnect()


# ===================================================
# Fase 6: Analisis Sumber menggunakan Fsaverage
# ===================================================
print("\n\n--- Fase 6: Memulai Analisis Sumber Otak (Menggunakan Fsaverage) ---")

# Langkah 6.1: Menyiapkan Path Anatomi dan Mengunduh Fsaverage
# Kita akan menggunakan 'fsaverage', template otak standar MNE.
# Ini lebih andal karena tidak memerlukan FreeSurfer.
subjects_dir = sample_data_folder.parent
subject = "fsaverage"

# Baris ini akan mengunduh fsaverage secara otomatis jika belum ada.
print("Memastikan anatomi fsaverage tersedia...")
mne.datasets.fetch_fsaverage(subjects_dir=subjects_dir, verbose=False)
print("Anatomi Fsaverage siap.")

# Langkah 6.2: Menghitung Forward Solution
print("Membuat model konduktivitas kepala (BEM) untuk fsaverage...")
# Membuat model BEM (Boundary Element Model) untuk fsaverage
model = mne.make_bem_model(subject=subject, ico=4, subjects_dir=subjects_dir)
bem_sol = mne.make_bem_solution(model)

print("Membuat source space untuk fsaverage...")
# Membuat model sumber (source space) di korteks fsaverage
src = mne.setup_source_space(subject, spacing='oct6', subjects_dir=subjects_dir, add_dist=False)

# PENTING: Gunakan transformasi standar 'fsaverage' karena kita menggunakan
# model otak template, bukan MRI spesifik subjek 'sample'.
trans = 'fsaverage'

print("Membuat forward solution...")
forward = mne.make_forward_solution(
    epochs.info,
    trans=trans,
    src=src,
    bem=bem_sol,
    eeg=True,
    mindist=5.0,
    n_jobs=1,
    verbose=False
)

# Langkah 6.3: Menyiapkan 'Inverse Operator'
print("Menghitung matriks kovarians noise dari baseline...")
noise_cov = mne.compute_covariance(epochs, tmax=0.0, method=['shrunk', 'empirical'], verbose=False)
inverse_operator = mne.minimum_norm.make_inverse_operator(epochs.info, forward, noise_cov, loose=0.2, depth=0.8, verbose=False)
print("Inverse operator berhasil dibuat.")

# Langkah 6.4: Menerapkan Inverse Solution pada Data SSVEP (Tidak Berubah)
evoked_ssvep = epochs['ssvep_stim'].average()
method = "dSPM"
snr = 3.0
lambda2 = 1.0 / snr ** 2

# Langkah 6.5: Analisis Frekuensi di Source Space & Visualisasi
print("\nMemvisualisasikan sumber aktivitas 12 Hz di otak...")
freqs = np.array([TARGET_FREQ])

# Fungsi ini mengembalikan data power dari waktu ke waktu (multi-dimensi)
stc_power_data, _ = mne.minimum_norm.source_induced_power(
    epochs['ssvep_stim'],
    inverse_operator=inverse_operator,
    freqs=freqs,
    lambda2=lambda2,
    method=method,
    n_cycles=5,
    n_jobs=-1,
    verbose=False
)

print("Menghitung rata-rata power di sepanjang waktu...")
# .squeeze() untuk menghilangkan dimensi yang tidak perlu
# .mean(axis=-1) untuk merata-ratakan dimensi terakhir (waktu)
power_avg_over_time = stc_power_data.squeeze().mean(axis=-1)


# Bungkus hasil rata-rata ke dalam objek SourceEstimate untuk plotting
print("Membungkus hasil data ke dalam objek SourceEstimate...")
vertices = [s['vertno'] for s in src]
stc_to_plot = mne.SourceEstimate(
    power_avg_over_time[:, np.newaxis],  # Tambahkan dimensi waktu dummy
    vertices=vertices,
    tmin=0.0,
    tstep=1.0,  # Dummy tstep
    subject=subject
)

print("Membuat plot visualisasi...")
brain_plot = stc_to_plot.plot(
    subject=subject,
    subjects_dir=subjects_dir,
    surface='inflated',
    hemi='both',
    time_label=f'Power at {TARGET_FREQ} Hz',
    views=['lat', 'med'],
    initial_time=0,
    size=(800, 600)
)
print("Visualisasi selesai")

# publish the simulation with all SNR values and the optimal threshold
# run_bci_simulation(all_snr_values, optimal_threshold)