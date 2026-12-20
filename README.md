# Fiat-Tipo-Can-Analyzing
Can data 
# Fiat Egea (356/357) CAN-BUS & UDS Notları

Bu depo, Fiat Egea (356/357) gösterge paneli ve araç kontrol üniteleri üzerinde yapılan CAN-BUS analizleri, UDS teşhis komutları ve SimHub entegrasyonuna yönelik köprü mimarisi notlarını içerir.

## 1. UDS Teşhis Adresleme ve İşlemler

| Parametre / Adres | Açıklama |
| :--- | :--- |
| **`0x18DA60F1`** | Gösterge paneli (IPC) teşhis iletişimi için kullanılan 29-bit hedef adresi. |
| **Oturum Kontrolleri** | Varsayılan (Default) ve Genişletilmiş (Extended) teşhis oturum geçişleri bu adres üzerinden yürütüldü. |
| **Okuma / Teşhis İşlemleri** | Kilometre (odometer), şasi numarası (VIN) ve arıza kodu (DTC) okuma/yönetim süreçleri test edildi. |

## 2. Aktüatör ve Gösterge Testleri (UDS Servisleri)

* **`0x2F` Servis Kodu (InputOutputControlByIdentifier):** Gösterge panelindeki ibrelerin ve ikaz lambalarının doğrudan kontrolü ve aktüatör testleri bu servis kodu üzerinden doğrulandı.

## 3. Broadcast (Yayın) Mesajları ve SimHub Entegrasyonu

Oyun verilerini (telemetri) fiziksel gösterge paneline aktarmak için oluşturulan köprü mimarisinde aşağıdaki mesaj yapıları üzerinde çalışıldı:

* **29-bit Mesaj Yapıları:** Teşhis ve kontrol ünitesi haberleşmesinde test edildi.
* **11-bit Yayın (Broadcast) ID'leri:** Motor devri (RPM), araç hızı ve durum bilgilerini simüle etmek için denemeler yapıldı.
* **Hedef Mimari:** Bilgisayardaki SimHub ve benzeri oyun yazılımlarından alınan telemetri verilerinin USB-CAN arayüzü üzerinden gösterge paneline aktarılması.

---

> **Not:** Ham hex veri çerçeveleri (payload byte'ları) veya tam `.dbc` tanımları eklendikçe bu bölüm güncellenecektir.


# Fiat Egea (356/357) CAN-BUS & UDS Notes

This repository contains CAN-BUS analysis notes, UDS diagnostic commands, and bridge architecture details for the Fiat Egea (356/357) instrument cluster and vehicle control units, including SimHub integration experiments.

## 1. UDS Diagnostic Addressing & Operations

| Parameter / Address | Description |
| :--- | :--- |
| **`0x18DA60F1`** | 29-bit target address used for instrument cluster (IPC) diagnostic communication. |
| **Session Controls** | Default and Extended diagnostic session transitions were performed over this address. |
| **Read / Diagnostic Operations** | Odometer, VIN, and Diagnostic Trouble Code (DTC) reading and management processes were tested. |

## 2. Actuator & Gauge Tests (UDS Services)

* **`0x2F` Service Code (InputOutputControlByIdentifier):** Direct control of instrument cluster needles and warning lamps, as well as actuator tests, were verified using this service code.

## 3. Broadcast Messages & SimHub Integration

The following message structures were tested for the bridge architecture designed to transfer game telemetry data to the physical instrument cluster:

* **29-bit Message Structures:** Tested during diagnostic and control unit communication.
* **11-bit Broadcast IDs:** Experimented with to simulate engine RPM, vehicle speed, and status data.
* **Target Architecture:** Forwarding telemetry data from SimHub and similar simulation software on a PC to the instrument cluster via a USB-CAN interface.

---

> **Note:** This section will be updated as raw hex data frames (payload bytes) or complete `.dbc` definitions are added.