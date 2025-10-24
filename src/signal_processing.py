# src/signal_processing.py
"""
Modul untuk Signal Processing dan kalkulasi fitur (SNR).
"""
import mne
import numpy as np
from src import config

def predict_ssvep_snr(epoch_data, sfreq, target_freq):
    """
    Menganalisis satu epoch dan menghitung SNR di frekuensi target.
    epoch_data shape: (n_channels, n_samples)
    """
    # psds shape: (n_channels, n_freqs)
    psds, freqs = mne.time_frequency.psd_array_welch(epoch_data, sfreq=sfreq, 
                                                    fmin=5, fmax=50, verbose=False)
    psds_mean = psds.mean(axis=0)  # Rata-rata across channels

    # Tentukan area sinyal dan noise
    signal_mask = (freqs >= target_freq - 0.5) & (freqs <= target_freq + 0.5)
    noise_mask = ((freqs >= target_freq - 1.5) & (freqs < target_freq - 0.6)) | \
                 ((freqs > target_freq + 0.6) & (freqs <= target_freq + 1.5))

    signal_power = psds_mean[signal_mask].mean() if np.any(signal_mask) else 0.0
    noise_power = psds_mean[noise_mask].mean() if np.any(noise_mask) else 1e-9 # Hindari / 0

    if np.isnan(signal_power) or np.isnan(noise_power) or noise_power == 0:
        return 0.0
        
    return float(signal_power / noise_power)

def calibrate_threshold(epochs, target_freq):
    """
    Menghitung nilai SNR untuk semua epoch dan menentukan threshold optimal.
    
    Returns:
        tuple: (all_snr_values, optimal_threshold, snr_ssvep, snr_non_ssvep)
    """
    print("\n[Signal Proc] Memulai kalibrasi threshold...")
    all_epoch_data = epochs.get_data(copy=True)
    true_labels = epochs.events[:, -1]
    sfreq = epochs.info['sfreq']
    ssvep_event_code = config.EVENT_ID['ssvep_stim']

    snr_ssvep = []
    snr_non_ssvep = []
    all_snr_values = []

    for i in range(len(all_epoch_data)):
        snr_value = predict_ssvep_snr(all_epoch_data[i], sfreq, target_freq)
        all_snr_values.append(snr_value)
        if true_labels[i] == ssvep_event_code:
            snr_ssvep.append(snr_value)
        else:
            snr_non_ssvep.append(snr_value)

    mean_snr_signal = np.mean(snr_ssvep)
    mean_snr_noise = np.mean(snr_non_ssvep)
    
    optimal_threshold = (mean_snr_signal + mean_snr_noise) / 2
    
    print(f"[Signal Proc] Kalibrasi selesai. Threshold optimal: {optimal_threshold:.4f}")
    
    return all_snr_values, optimal_threshold, snr_ssvep, snr_non_ssvep