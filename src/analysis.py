# src/analysis.py
"""
Modul untuk visualisasi data, evaluasi model, dan analisis sumber.
"""
import matplotlib.pyplot as plt
import numpy as np
import mne
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
from . import config # Impor config lokal

def plot_snr_distribution(snr_ssvep, snr_non_ssvep, threshold):
    """Menampilkan histogram distribusi SNR."""
    print("[Analysis] Menampilkan plot distribusi SNR...")
    plt.figure(figsize=(10, 6))
    plt.hist(snr_non_ssvep, bins=20, alpha=0.7, label='Bukan SSVEP (Noise)', color='gray')
    plt.hist(snr_ssvep, bins=20, alpha=0.7, label='SSVEP (Sinyal)', color='skyblue')
    plt.axvline(threshold, color='r', linestyle='--', label=f'Optimal Threshold ({threshold:.4f})')
    plt.xlabel("Nilai SNR")
    plt.ylabel("Jumlah Epoch")
    plt.title("Distribusi SNR & Threshold Optimal")
    plt.legend()
    plt.show()

def plot_confusion_matrix(true_labels, all_snr_values, threshold):
    """Menghitung akurasi dan menampilkan confusion matrix."""
    print("[Analysis] Menampilkan plot confusion matrix...")
    ssvep_event_code = config.EVENT_ID['ssvep_stim']
    
    # Konversi ke label biner (SSVEP vs Non-SSVEP)
    predictions = [ssvep_event_code if snr > threshold else 1 for snr in all_snr_values]
    true_labels_binary = [ssvep_event_code if label == ssvep_event_code else 1 for label in true_labels]

    accuracy = accuracy_score(true_labels_binary, predictions)
    print(f"[Analysis] Akurasi Detektor: {accuracy * 100:.2f}%")

    cm = confusion_matrix(true_labels_binary, predictions)
    labels_for_plot = ['Bukan SSVEP', 'SSVEP']
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels_for_plot)
    disp.plot(cmap=plt.cm.Blues)
    plt.title("Confusion Matrix (dengan Threshold Optimal)")
    plt.show()

def run_source_localization(epochs):
    """
    Melakukan analisis sumber MNE (Fase 6 dari kode asli) menggunakan fsaverage.
    """
    print("\n--- [Analysis] Memulai Analisis Sumber Otak (Fsaverage) ---")
    
    # 1. Setup path Fsaverage
    try:
        sample_data_folder = mne.datasets.sample.data_path()
        subjects_dir = sample_data_folder.parent
        subject = "fsaverage"
        print("[Analysis] Memastikan anatomi fsaverage tersedia...")
        mne.datasets.fetch_fsaverage(subjects_dir=subjects_dir, verbose=False)
        print("[Analysis] Anatomi Fsaverage siap.")
    except Exception as e:
        print(f"Gagal memuat fsaverage. Error: {e}")
        return

    # 2. Hitung Forward Solution
    print("[Analysis] Membuat model BEM dan source space...")
    model = mne.make_bem_model(subject=subject, ico=4, subjects_dir=subjects_dir)
    bem_sol = mne.make_bem_solution(model)
    src = mne.setup_source_space(subject, spacing='oct6', subjects_dir=subjects_dir, add_dist=False)
    trans = 'fsaverage' # Menggunakan transformasi template standar

    print("[Analysis] Membuat forward solution...")
    forward = mne.make_forward_solution(
        epochs.info, trans=trans, src=src, bem=bem_sol,
        eeg=True, mindist=5.0, n_jobs=1, verbose=False
    )

    # 3. Siapkan Inverse Operator
    print("[Analysis] Menghitung covariance matrix...")
    noise_cov = mne.compute_covariance(epochs, tmax=0.0, method=['shrunk', 'empirical'], verbose=False)
    inverse_operator = mne.minimum_norm.make_inverse_operator(
        epochs.info, forward, noise_cov, loose=0.2, depth=0.8, verbose=False
    )
    print("[Analysis] Inverse operator berhasil dibuat.")

    # 4. Analisis Frekuensi di Source Space
    print("[Analysis] Menghitung power di source space...")
    freqs = np.array([config.TARGET_FREQ])
    lambda2 = 1.0 / config.SOURCE_SNR ** 2

    stc_power_data, _ = mne.minimum_norm.source_induced_power(
        epochs['ssvep_stim'],
        inverse_operator=inverse_operator,
        freqs=freqs,
        lambda2=lambda2,
        method=config.SOURCE_METHOD,
        n_cycles=5,
        n_jobs=-1,
        verbose=False
    )

    # Rata-ratakan power sepanjang waktu
    power_avg_over_time = stc_power_data.squeeze().mean(axis=-1)
    vertices = [s['vertno'] for s in src]
    stc_to_plot = mne.SourceEstimate(
        power_avg_over_time[:, np.newaxis], # Tambah dimensi waktu dummy
        vertices=vertices,
        tmin=0.0,
        tstep=1.0, # Dummy tstep
        subject=subject
    )

    # 5. Visualisasi
    print("[Analysis] Membuat plot visualisasi otak...")
    stc_to_plot.plot(
        subject=subject,
        subjects_dir=subjects_dir,
        surface='inflated',
        hemi='both',
        time_label=f'Power at {config.TARGET_FREQ} Hz',
        views=['lat', 'med'],
        initial_time=0,
        size=(800, 600)
    )
    print("[Analysis] Visualisasi sumber selesai.")