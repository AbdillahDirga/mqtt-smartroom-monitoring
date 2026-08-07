# MQTT Smart Room Monitoring

Implementasi komunikasi MQTT menggunakan Python dan Mosquitto Broker pada studi kasus Smart Room Monitoring untuk mata kuliah Cyber Physical System (CPS).

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![MQTT](https://img.shields.io/badge/MQTT-Mosquitto-green)](https://mqtt.org/)
[![Mosquitto](https://img.shields.io/badge/Broker-Mosquitto-orange)](https://mosquitto.org/)

## Deskripsi Sistem

Sistem mensimulasikan sensor ruangan yang mengirimkan data secara periodik menggunakan protokol MQTT.

Parameter yang dikirim:

- Temperature (°C)
- Light Intensity (lux)
- Air Quality (ppm)
- Gas/Smoke (ppm)
- Motion Detection

Data dikirim setiap 1,5 detik dari Publisher ke Mosquitto Broker dan diterima oleh Subscriber.

---

## Daftar Isi

- [Deskripsi Sistem](#deskripsi-sistem)
- [Software yang Dibutuhkan](#software-yang-dibutuhkan)
- [Konfigurasi Pengujian](#konfigurasi-pengujian)
- [Menjalankan Program](#menjalankan-program)
- [Struktur Topik MQTT](#struktur-topik-mqtt)
- [Fitur yang Diimplementasikan](#fitur-yang-diimplementasikan)
- [Hasil Pengujian](#hasil-pengujian)

## Software yang Dibutuhkan

### 1. Python

Versi yang digunakan:

```
Python 3.12
```

Cek instalasi:

```bash
python3 --version
```

### 2. Mosquitto Broker

Instalasi pada Ubuntu/WSL:

```bash
sudo apt update
sudo apt install mosquitto mosquitto-clients -y
```

Cek instalasi:

```bash
mosquitto -h
```

### 3. Paho MQTT

Buat virtual environment:

```bash
python3 -m venv venv
```

Aktifkan virtual environment:

```bash
source venv/bin/activate
```

Install library:

```bash
pip install paho-mqtt
```

Cek instalasi:

```bash
pip list
```

---


## Konfigurasi Pengujian

### Skenario 1 - Komunikasi Dasar Publisher-Subscriber

Publisher:

```python
client.publish(topic, message)
```

Subscriber:

```python
client.subscribe(topic)
```

---

### Skenario 2 - QoS 0

Publisher:

```python
client.publish(topic, message, qos=0)
```

Subscriber:

```python
client.subscribe(topic, qos=0)
```

### Skenario 3 - QoS 1

Publisher:

```python
client.publish(topic, message, qos=1)
```

Subscriber:

```python
client.subscribe(topic, qos=1)
```

### Skenario 4 - QoS 2

Publisher:

```python
client.publish(topic, message, qos=2)
```

Subscriber:

```python
client.subscribe(topic, qos=2)
```

### Skenario 5 - Multiple Topic

Topik yang digunakan:

```text
smartroom/temperature
smartroom/light
smartroom/airquality
smartroom/gassmoke
smartroom/motion
```

Subscriber melakukan subscribe ke seluruh topik tersebut.

---

### Skenario 6 - Wildcard +

Subscriber:

```python
client.subscribe("smartroom/+", qos=2)
```

Wildcard `+` mewakili satu level topik.

Topik yang diterima:

```text
smartroom/temperature
smartroom/light
smartroom/airquality
smartroom/gassmoke
smartroom/motion
```

### Skenario 7 - Wildcard #

Struktur topik:

```text
smartroom/floor1/temperature
smartroom/floor1/light
smartroom/floor1/airquality
smartroom/floor1/gassmoke
smartroom/floor1/motion

smartroom/floor2/temperature
smartroom/floor2/light
smartroom/floor2/airquality
smartroom/floor2/gassmoke
smartroom/floor2/motion
```

Subscriber:

```python
client.subscribe("smartroom/#", qos=2)
```

## Menjalankan Program

### 1. Jalankan Mosquitto Broker

```bash
sudo systemctl start mosquitto
```

Cek status broker:

```bash
sudo systemctl status mosquitto
```

---

### 2. Jalankan Subscriber

```bash
source venv/bin/activate
python3 subscriber.py
```

---

### 3. Jalankan Publisher

Buka terminal baru:

```bash
source venv/bin/activate
python3 publisher.py
```

---

## Struktur Topik MQTT

### Pengujian Multiple Topic

```
smartroom/temperature
smartroom/light
smartroom/airquality
smartroom/gassmoke
smartroom/motion
```

### Pengujian Wildcard #

```
smartroom/floor1/temperature
smartroom/floor1/light
smartroom/floor1/airquality
smartroom/floor1/gassmoke
smartroom/floor1/motion

smartroom/floor2/temperature
smartroom/floor2/light
smartroom/floor2/airquality
smartroom/floor2/gassmoke
smartroom/floor2/motion
```

---

## Fitur yang Diimplementasikan

- MQTT Publish-Subscribe
- QoS 0 (At Most Once)
- QoS 1 (At Least Once)
- QoS 2 (Exactly Once)
- Multiple Topic
- Wildcard +
- Wildcard #

---

## Hasil Pengujian

### Skenario 1 - Komunikasi Dasar Publisher-Subscriber

<p align="center">
  <img src="images/Komunikasi_Dasar.png" width="900">
</p>

### Skenario 2 - QoS 0

<p align="center">
  <img src="images/QoS_0.png" width="900">
</p>

### Skenario 3 - QoS 1

<p align="center">
  <img src="images/QoS_1.png" width="900">
</p>

### Skenario 4 - QoS 2

<p align="center">
  <img src="images/QoS_2.png" width="900">
</p>

### Skenario 5 - Multiple Topic

<p align="center">
  <img src="images/Multiple_Topics.png" width="900">
</p>

### Skenario 6 - Wildcard +

<p align="center">
  <img src="images/Wildcard_Topic_(+).png" width="900">
</p>

### Skenario 7 - Wildcard #

<p align="center">
  <img src="images/Wildcard_Topic_hash.png" width="900">
</p>