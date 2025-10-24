# run_iot_device.py
"""
Entry Point untuk menjalankan Perangkat IoT Virtual (Subscriber).
"""
import time
from src.mqtt_client import create_iot_device_client
from src import config # Impor config untuk referensi (jika perlu)

def on_device_message(client, userdata, msg):
    """Callback spesifik untuk perangkat ini ketika menerima pesan."""
    command = msg.payload.decode()
    print(f"[DEVICE] Menerima Perintah: {command}")

    # Logika spesifik perangkat
    if command == "LIGHT/ON":
        print("💡 [DEVICE] Status Lampu: MENYALA")
    elif command == "LIGHT/OFF":
        print("🔌 [DEVICE] Status Lampu: MATI")
    else:
        print(f"[DEVICE] Perintah tidak dikenali: {command}")

def main():
    """Fungsi utama untuk menjalankan perangkat."""
    print("\n--- Menjalankan Perangkat IoT Virtual ---")
    
    # Buat client dan teruskan fungsi logikanya
    client = create_iot_device_client(on_message_callback=on_device_message)

    if client is None:
        print("[DEVICE] Gagal memulai client MQTT. Keluar.")
        return

    try:
        # Biarkan script tetap berjalan untuk mendengarkan
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[DEVICE] Simulasi perangkat dihentikan oleh pengguna.")
    finally:
        # Hentikan loop dan putuskan koneksi
        if client:
            client.loop_stop()
            client.disconnect()
            print("[DEVICE] Koneksi diputus.")

if __name__ == "__main__":
    main()