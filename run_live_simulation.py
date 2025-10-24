# run_live_simulation.py
"""
Entry Point untuk menjalankan Simulasi BCI -> IoT (Publisher).
Script ini akan:
1. Memuat data
2. Mengkalibrasi threshold
3. Menjalankan simulasi pengiriman perintah MQTT
"""
import time
from src import config
from src.data_loader import load_and_prepare_epochs
from src.signal_processing import calibrate_threshold
from src.mqtt_client import create_bci_controller_client

def run_simulation(snr_values, threshold, client):
    """Loop utama untuk simulasi BCI."""
    print("\n[CONTROLLER] Memulai simulasi BCI dalam 3 detik...")
    time.sleep(3)

    for i, snr_value in enumerate(snr_values):
        if snr_value > threshold:
            command = "LIGHT/ON"
        else:
            command = "LIGHT/OFF"

        print(f"[CONTROLLER] Epoch {i+1}/{len(snr_values)}: SNR={snr_value:.4f} -> Mengirim: {command}")
        client.publish(config.MQTT_TOPIC_COMMANDS, command)
        time.sleep(1) # Jeda antar perintah (simulasi)

    print("\n[CONTROLLER] Simulasi selesai.")

def main():
    print("--- Menjalankan Skenario Simulasi BCI-IoT ---")

    # 1. Muat Data
    epochs, _, _ = load_and_prepare_epochs()
    if epochs is None:
        return

    # 2. Kalibrasi
    all_snr, threshold, _, _ = calibrate_threshold(epochs, config.TARGET_FREQ)

    # 3. Hubungkan ke MQTT
    client = create_bci_controller_client()
    if client is None:
        print("[CONTROLLER] Gagal memulai. Keluar.")
        return
        
    # Beri waktu client untuk terhubung
    time.sleep(2) 

    # 4. Jalankan Simulasi
    try:
        run_simulation(all_snr, threshold, client)
    except KeyboardInterrupt:
        print("\n[CONTROLLER] Simulasi dihentikan oleh pengguna.")
    finally:
        if client:
            client.loop_stop()
            client.disconnect()
            print("[CONTROLLER] Koneksi MQTT diputus.")

if __name__ == "__main__":
    main()