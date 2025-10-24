# src/data_loader.py
"""
Modul untuk memuat dan melakukan preprocessing data EEG.
"""
import mne
from . import config # Impor dari file config di folder yang sama

def load_and_prepare_epochs():
    """
    Memuat dataset sample MNE, melakukan filter, dan epoching.
    
    Returns:
        tuple: (epochs, true_labels, sfreq)
    """
    print("\n[Data Loader] Mencari dataset 'sample'...")
    try:
        sample_data_folder = mne.datasets.sample.data_path()
        raw_fname = sample_data_folder / 'MEG' / 'sample' / 'sample_audvis_raw.fif'
    except Exception as e:
        print(f"Gagal menemukan data MNE. Pastikan sudah terinstal. Error: {e}")
        print("Coba jalankan: mne.datasets.sample.data_path(download=True)")
        return None, None, None

    raw = mne.io.read_raw_fif(raw_fname, preload=True, verbose=False)

    # Preprocessing
    raw.pick_types(meg=False, eeg=True, stim=True, eog=False)
    raw.filter(l_freq=config.FILTER_LOW, h_freq=config.FILTER_HIGH, 
               fir_design='firwin', verbose=False)

    # Epoching
    events = mne.find_events(raw, stim_channel='STI 014')
    epochs = mne.Epochs(raw, events=events,
                        event_id=config.EVENT_ID, tmin=config.EPOCH_TMIN, tmax=config.EPOCH_TMAX,
                        baseline=None, preload=True, verbose=False)

    # Memilih channel
    available_channels = [ch for ch in config.OCCIPITAL_CHANNELS if ch in epochs.ch_names]
    if not available_channels:
        raise RuntimeError(f"Channel oksipital tidak ditemukan: {config.OCCIPITAL_CHANNELS}")
        
    epochs.pick_channels(available_channels)
    print(f"[Data Loader] Data berhasil dimuat. Menggunakan {len(available_channels)} channel.")
    
    true_labels = epochs.events[:, -1]
    sfreq = epochs.info['sfreq']
    
    return epochs, true_labels, sfreq