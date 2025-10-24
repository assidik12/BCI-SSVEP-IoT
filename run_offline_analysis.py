# run_offline_analysis.py
"""
Entry Point untuk Analisis Offline.
Script ini akan:
1. Memuat data
2. Mengkalibrasi threshold
3. Menampilkan plot (Distribusi SNR, Confusion Matrix)
4. Menjalankan dan menampilkan Analisis Sumber (Source Localization)
"""
from src import config
from src.data_loader import load_and_prepare_epochs
from src.signal_processing import calibrate_threshold
from src.analysis import (
    plot_snr_distribution, 
    plot_confusion_matrix, 
    run_source_localization
)

def main():
    print("--- Menjalankan Skenario Analisis Offline BCI ---")
    
    # 1. Muat Data
    epochs, true_labels, _ = load_and_prepare_epochs()
    if epochs is None:
        return

    # 2. Kalibrasi
    all_snr, threshold, snr_ssvep, snr_non_ssvep = calibrate_threshold(
        epochs, config.TARGET_FREQ
    )

    print("\n[Analysis] Menampilkan hasil plot. Tutup jendela plot untuk melanjutkan...")

    # 3. Tampilkan Plot Evaluasi
    plot_snr_distribution(snr_ssvep, snr_non_ssvep, threshold)
    plot_confusion_matrix(true_labels, all_snr, threshold)

    # 4. Jalankan Analisis Sumber (Source Localization)
    # Ini mungkin memakan waktu
    run_source_localization(epochs)

    print("\n--- Analisis Offline Selesai ---")

if __name__ == "__main__":
    main()