# src/mqtt_client.py
"""
Modul helper untuk membuat koneksi MQTT.
"""
import paho.mqtt.client as mqtt
from . import config

def create_bci_controller_client():
    """Membuat dan menghubungkan client MQTT untuk BCI Controller (Publisher)."""
    
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print(f"[CONTROLLER] Berhasil terhubung ke Broker MQTT ({config.MQTT_BROKER}).")
        else:
            print(f"[CONTROLLER] Gagal terhubung, kode status: {rc}")

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, config.BCI_CLIENT_ID)
    client.on_connect = on_connect
    
    try:
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, 60)
        client.loop_start()
        return client
    except Exception as e:
        print(f"[CONTROLLER] Gagal terhubung ke MQTT: {e}")
        return None

def create_iot_device_client(on_message_callback):
    """
    Membuat dan menghubungkan client MQTT untuk Perangkat IoT (Subscriber).
    Membutuhkan fungsi callback untuk menangani pesan yang masuk.
    """
    
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print(f"[DEVICE] Berhasil terhubung ke Broker MQTT ({config.MQTT_BROKER}).")
            client.subscribe(config.MQTT_TOPIC_COMMANDS)
            print(f"[DEVICE] Mendengarkan di topik '{config.MQTT_TOPIC_COMMANDS}'...")
        else:
            print(f"[DEVICE] Gagal terhubung, kode status: {rc}")

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, config.DEVICE_CLIENT_ID)
    client.on_connect = on_connect
    client.on_message = on_message_callback # Menggunakan callback yang di-pass
    
    try:
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, 60)
        client.loop_start()
        return client
    except Exception as e:
        print(f"[DEVICE] Gagal terhubung ke MQTT: {e}")
        return None