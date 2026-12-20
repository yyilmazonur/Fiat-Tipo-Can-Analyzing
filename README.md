# Fiat Egea / Tipo (356/357) CAN-BUS, UDS & `.PAR` Analysis

[English](#english) | [Türkçe](#türkçe)

---

## English

This repository contains CAN-BUS analysis notes, UDS diagnostic command sets extracted from `.PAR` files, firmware reverse engineering notes, and Custom PROXI configuration details for the Fiat Egea / Tipo (356/357) platform, including SimHub integration experiments.

### Repository Contents

| File | Description |
| :--- | :--- |
| **`fiat_egea_can.py`** | Python definitions and diagnostic command templates (`0x18DA60F1`, session controls, UDS services). |
| **`fiat_egea_356.dbc`** | DBC database template compatible with tools like SavvyCAN for inspecting 29-bit UDS IPC requests. |
| **`LICENSE`** | MIT License (open-source distribution, provided "as is"). |

### 1. `.PAR` File Extraction & UDS Diagnostic Addressing

UDS diagnostic and CAN-BUS command sets were extracted from Fiat Egea / Tipo (356/357) `.PAR` files, covering the core data structures used for instrument cluster (IPC) communication:

* **`0x18DA60F1`:** 29-bit target address used for instrument cluster (IPC) diagnostic communication.
* **Session Controls:** Default and Extended diagnostic session transitions (`0x10`) were performed over this address.
* **Read / Diagnostic Operations:** Odometer, VIN (`0x22`), and Diagnostic Trouble Code / DTC (`0x19`) reading and management processes were tested.

### 2. Actuator & Gauge Tests (UDS Services)

* **`0x2F` Service Code (`InputOutputControlByIdentifier`):** Direct control of instrument cluster needles and warning lamps, as well as actuator tests, were verified using this service code.

### 3. Firmware Analysis (`swpkg` / `bin` / `hex`)

* **`VUPFMT02` (`.swpkg`) Firmware:** Custom-formatted `.swpkg` firmware packages along with `bin` and `hex` structures were analyzed for automotive multimedia unit reverse engineering.

### 4. Custom PROXI Configuration & Hardware Activations

Using **MultiECUScan**, `Custom PROXI` alignment byte arrays were adjusted to activate and configure OEM features, including:
* Cornering lights
* Daytime Running Lights (DRL) menu
* Boot / startup logo customization

### 5. Broadcast Messages & SimHub Integration

* **29-bit Message Structures:** Tested during diagnostic and control unit communication.
* **11-bit Broadcast IDs:** Experimented with to simulate engine RPM, vehicle speed, and status data.
* **Target Architecture:** Forwarding telemetry data from SimHub and similar simulation software on a PC to the physical instrument cluster via a USB-CAN interface and custom Python bridges.

### License & Disclaimer

This project is licensed under the **MIT License** — see the [`LICENSE`](LICENSE) file for details. All scripts and data are provided "as is" for educational and research purposes only.

---

## Türkçe

Bu depo, Fiat Egea / Tipo (356/357) platformu üzerinde yapılan CAN-BUS analizlerini, `.PAR` dosyalarından çıkarılan UDS teşhis komut setlerini, firmware tersine mühendislik notlarını, Custom PROXI yapılandırma detaylarını ve SimHub entegrasyon denemelerini içerir.

### Depo İçeriği

| Dosya | Açıklama |
| :--- | :--- |
| **`fiat_egea_can.py`** | Python tanımlamaları ve teşhis komut şablonları (`0x18DA60F1`, oturum kontrolleri, UDS servisleri). |
| **`fiat_egea_356.dbc`** | 29-bit UDS IPC isteklerini incelemek için SavvyCAN gibi araçlarla uyumlu DBC veritabanı şablonu. |
| **`LICENSE`** | MIT Lisansı (açık kaynak dağıtımı, "olduğu gibi" sunulmaktadır). |

### 1. `.PAR` Dosyası Analizi ve UDS Teşhis Adresleme

Fiat Egea / Tipo (356/357) `.PAR` dosyalarından çıkarılan UDS teşhis ve CAN-BUS komut setleri, gösterge paneli (IPC) iletişimi için kullanılan temel veri yapılarını kapsar:

* **`0x18DA60F1`:** Gösterge paneli (IPC) teşhis iletişimi için kullanılan 29-bit hedef adresi.
* **Oturum Kontrolleri:** Varsayılan (Default) ve Genişletilmiş (Extended) teşhis oturum geçişleri (`0x10`) bu adres üzerinden yürütüldü.
* **Okuma / Teşhis İşlemleri:** Kilometre (odometer), şasi numarası / VIN (`0x22`) ve arıza kodu / DTC (`0x19`) okuma ve yönetim süreçleri test edildi.

### 2. Aktüatör ve Gösterge Testleri (UDS Servisleri)

* **`0x2F` Servis Kodu (`InputOutputControlByIdentifier`):** Gösterge panelindeki ibrelerin ve ikaz lambalarının doğrudan kontrolü ve aktüatör testleri bu servis kodu üzerinden doğrulandı.

### 3. Firmware Analizi (`swpkg` / `bin` / `hex`)

* **`VUPFMT02` (`.swpkg`) Firmware:** Özel formattaki `.swpkg` firmware paketleri ile `bin` ve `hex` yapıları, otomotiv multimedya ünitesi tersine mühendisliği kapsamında analiz edildi.

### 4. Custom PROXI Konfigürasyonu ve Donanım Aktivasyonları

**MultiECUScan** üzerinden `Custom PROXI` hizalama byte dizileri düzenlenerek aşağıdaki OEM özellikler aktive ve konfigüre edildi:
* Viraj aydınlatması
* Gündüz sürüş farları (DRL) menüsü
* Açılış logosu özelleştirme

### 5. Broadcast Mesajları ve SimHub Entegrasyonu

* **29-bit Mesaj Yapıları:** Teşhis ve kontrol ünitesi haberleşmesinde test edildi.
* **11-bit Yayın (Broadcast) ID'leri:** Motor devri (RPM), araç hızı ve durum bilgilerini simüle etmek için denemeler yapıldı.
* **Hedef Mimari:** Bilgisayardaki SimHub ve benzeri simülasyon yazılımlarından alınan telemetri verilerinin USB-CAN arayüzü ve özel Python köprüleri üzerinden fiziksel gösterge paneline aktarılması.

### Lisans ve Sorumluluk Reddi

Bu proje **MIT Lisansı** ile lisanslanmıştır — detaylar için [`LICENSE`](LICENSE) dosyasına bakabilirsiniz. Tüm betikler ve veriler yalnızca eğitim ve araştırma amaçlı olarak "olduğu gibi" sunulmaktadır.