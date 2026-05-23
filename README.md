# Smart Campus Announcement System

**BİL 3204 — Yazılım Mimari ve Tasarımı · Final Projesi**

Üniversite kampüsünde duyuruların merkezi olarak yayınlanması ve kullanıcıların tercih ettikleri kanallardan (e-posta, SMS, mobil push) bilgilendirilmesini simüle eden, katmanlı mimari ve tasarım desenleriyle geliştirilmiş bir Python uygulaması.

> Gerçek e-posta/SMS servisi kullanılmaz; bildirimler konsola yazdırılır.

---

## İçindekiler

- [Proje amacı](#proje-amacı)
- [Kullanılan design pattern'ler](#kullanılan-design-patternler)
- [Katmanlı mimari](#katmanlı-mimari)
- [Proje yapısı](#proje-yapısı)
- [Gereksinimler](#gereksinimler)
- [Kurulum](#kurulum)
- [Çalıştırma](#çalıştırma)
- [Örnek senaryo](#örnek-senaryo)
- [Konsol çıktıları](#konsol-çıktıları)
- [Testler](#testler)
- [Öğrenci bilgisi](#öğrenci-bilgisi)

---

## Proje amacı

Kampüs ortamında farklı birimler farklı kanallardan duyuru yapabildiği için iletişim dağınık ve tutarsız hale gelir. Bu proje şu problemi modeller:

| Problem | Çözüm |
|---------|--------|
| Farklı duyuru türleri (sınav, etkinlik, kütüphane, yemekhane) | Tip bazlı `Announcement` hiyerarşisi + `AnnouncementFactory` |
| Farklı kullanıcı tipleri (öğrenci, öğretmen) | `User` taban sınıfı + rol bazlı `Observer` |
| Otomatik bilgilendirme | `AnnouncementPublisher` → `Observer.update()` |
| Çoklu bildirim kanalları | `NotificationFactory` + kanal stratejileri |
| Merkezi loglama | Thread-safe **Singleton** `Logger` |

Amaç yalnızca çalışan kod değil; **genişletilebilir, test edilebilir ve katmanlara ayrılmış** bir yazılım mimarisi sunmaktır.

---

## Kullanılan design pattern'ler

### Observer Pattern

Yeni duyuru yayınlandığında abone kullanıcılar otomatik bilgilendirilir.

| Rol | Sınıf |
|-----|--------|
| Subject | `AnnouncementPublisher` |
| Observer (ABC) | `Observer` |
| Concrete Observer | `StudentObserver`, `TeacherObserver` |

```text
publish(announcement) → notify() → update() → on_notify → bildirim gönderimi
```

### Factory Pattern

Nesne oluşturma sorumluluğu merkezileştirilir; çağıran kod somut sınıf adını bilmez.

| Factory | Ürettiği nesneler |
|---------|-------------------|
| `AnnouncementFactory` | `ExamAnnouncement`, `EventAnnouncement`, `LibraryAnnouncement`, `FoodMenuAnnouncement` |
| `NotificationFactory` | `EmailNotification`, `SMSNotification`, `PushNotification` |

### Singleton Pattern

Sistem genelinde tek örneği olması gereken bileşenler:

| Sınıf | Dosya |
|-------|-------|
| `Logger` | `infrastructure/singleton/logger.py` |

Thread-safe double-checked locking ile uygulanmıştır.

### Abstract Base Class (ABC)

Java `interface` yerine Python `abc.ABC` kullanılır:

- `Announcement`, `Notification`, `Observer`, `Subject`, `User`

---

## Katmanlı mimari

Bağımlılık yönü: **dış katmanlar → iç katmanlar**. Domain hiçbir üst katmana bağımlı değildir.

```text
┌─────────────────────────────────────────┐
│  main.py          (giriş / senaryo)      │
├─────────────────────────────────────────┤
│  application/     (use case orkestrasyon)│
│    CampusService, NotificationDispatcher│
├─────────────────────────────────────────┤
│  domain/          (iş kuralları, desenler)│
│    entities, observers, factories,       │
│    notifications                         │
├─────────────────────────────────────────┤
│  infrastructure/  (teknik altyapı)     │
│    Logger, ConsoleNotificationSender     │
└─────────────────────────────────────────┘
```

| Katman | Sorumluluk |
|--------|------------|
| **main** | Demo senaryosunu başlatır |
| **application** | Kullanıcı kaydı, yayın, bildirim dağıtımını koordine eder |
| **domain** | Entity'ler, Observer, Factory, Notification stratejileri |
| **infrastructure** | Log, konsol çıktısı, Singleton |

---

## Proje yapısı

```text
210601029_SimelYüksel_FinalProje/
├── README.md
├── bil-3204_-yazilim-mimari-ve-tasarimi-final-projesi.pdf
└── smart_campus/
    ├── main.py
    ├── application/
    │   └── services/
    │       ├── campus_service.py
    │       └── notification_dispatcher.py
    ├── domain/
    │   ├── entities/
    │   ├── observers/
    │   ├── factories/
    │   └── notifications/
    ├── infrastructure/
    │   ├── singleton/
    │   └── console/
    └── tests/
        └── test_patterns.py
```

---

## Gereksinimler

- **Python 3.10+** (type hints, `match` ifadesi)
- Ek paket gerekmez (yalnızca standart kütüphane)

---

## Kurulum

```bash
# Projeyi klonlayın veya klasöre gidin
cd "/Users/simelyuksel/Desktop/210601029_SimelYüksel_FinalProje"

# Sanal ortam (önerilir)
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Bağımlılık yok; ek pip install gerekmez
```

---

## Çalıştırma

Tüm komutlar **proje kök dizininden** çalıştırılmalıdır. `PYTHONPATH=.` paket importları için zorunludur.

### Ana demo senaryosu

```bash
PYTHONPATH=. python3 smart_campus/main.py
```

### Pattern doğrulama testleri

```bash
PYTHONPATH=. python3 smart_campus/tests/test_patterns.py
```

### Modül olarak çalıştırma (alternatif)

```bash
PYTHONPATH=. python3 -m smart_campus.main
```

---

## Örnek senaryo

`main.py` aşağıdaki akışı uçtan uca çalıştırır:

| Adım | İşlem |
|------|--------|
| 1 | Öğrenci (`Student`) ve öğretmen (`Teacher`) oluşturulur |
| 2 | Bildirim tercihleri atanır (öğrenci: email+push, öğretmen: sms+email) |
| 3 | `StudentObserver` / `TeacherObserver` publisher'a subscribe edilir |
| 4 | `AnnouncementFactory` ile sınav duyurusu (`ExamAnnouncement`) üretilir |
| 5 | `AnnouncementPublisher.publish()` çağrılır |
| 6 | Observer'lar `update()` ile tetiklenir |
| 7 | `NotificationFactory` kullanıcı tercihine göre kanal nesneleri üretir |
| 8 | `Logger` (Singleton) tüm adımları loglar; bildirimler konsola yazılır |

```mermaid
sequenceDiagram
    participant Main
    participant CS as CampusService
    participant Pub as AnnouncementPublisher
    participant Obs as Observers
    participant NF as NotificationFactory
    participant Log as Logger

    Main->>CS: register_student / register_teacher
    CS->>Pub: subscribe(observers)
    Main->>CS: create_and_publish("exam")
    CS->>Pub: publish(announcement)
    Pub->>Obs: update(announcement)
    Obs->>CS: on_notify
    CS->>NF: create(channel)
    CS->>Log: info(...)
```

---

## Konsol çıktıları

### Başlangıç ve kayıt (log)

```text
2026-05-23 17:36:37 | INFO | smart_campus | === Smart Campus Scenario Started ===
2026-05-23 17:36:37 | INFO | smart_campus | Step 1 complete: users created
2026-05-23 17:36:37 | INFO | smart_campus | Step 2 complete: student channels=['email', 'push'] teacher channels=['sms', 'email']
2026-05-23 17:36:37 | INFO | smart_campus | Step 3 complete: 2 observer(s) subscribed
```

### Observer + Factory tetiklenmesi

```text
2026-05-23 17:36:37 | INFO | smart_campus | Announcement created via factory: type=exam id=ann-exam-001
2026-05-23 17:36:37 | INFO | smart_campus | StudentObserver notified: user=stu-210601029 announcement=ann-exam-001
2026-05-23 17:36:37 | INFO | smart_campus | TeacherObserver notified: user=tch-1042 announcement=ann-exam-001
```

### Bildirim simülasyonları (farklı formatlar)

**E-posta (öğrenci / öğretmen):**

```text
════════════════════════════════════════════════════
  📧  EMAIL NOTIFICATION
════════════════════════════════════════════════════
  From   : noreply@smartcampus.edu
  To     : ayse.yilmaz@smartcampus.edu
  ...
```

**Push (öğrenci):**

```text
  🔔  PUSH NOTIFICATION
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ┌─────────────────────────────────────────┐
  │ 🏫 New campus announcement              │
  ...
```

**SMS (öğretmen):**

```text
┌──────────────────────────────────────────────┐
│  📱  SMS NOTIFICATION                        │
├──────────────────────────────────────────────┤
│  To      : +90-555-1042                      │
...
```

### Senaryo özeti

```text
Scenario summary:
  • Subscribers : 2
  • Published   : BIL3204 Final Sınavı — Salon Değişikliği
  • Student prefs: ['email', 'push']
  • Teacher prefs: ['sms', 'email']
```

---

## Testler

`smart_campus/tests/test_patterns.py` şunları doğrular:

| Test | Doğrulanan pattern |
|------|-------------------|
| `test_singleton_logger_single_instance` | Singleton (thread-safe) |
| `test_announcement_factory_creates_correct_types` | Factory → `ExamAnnouncement` |
| `test_notification_factory_creates_correct_types` | Factory → Email/SMS/Push |
| `test_observer_notifies_subscribers` | Observer → student + teacher |

Beklenen çıktı:

```text
PASS  test_singleton_logger_single_instance
PASS  test_announcement_factory_creates_correct_types
PASS  test_notification_factory_creates_correct_types
PASS  test_observer_notifies_subscribers

4/4 pattern verification tests passed.
```

### Sık karşılaşılan hatalar

| Hata | Çözüm |
|------|--------|
| `ModuleNotFoundError: smart_campus` | `PYTHONPATH=.` ekleyin |
| `command not found: python` | `python3` kullanın |
| `Unsupported key '...'` | Duyuru tipi: `exam`, `event`, `library`, `food_menu` |

---

## Öğrenci bilgisi

| Alan | Değer |
|------|--------|
| Ders | BİL 3204 — Yazılım Mimari ve Tasarımı |
| Proje | Smart Campus Announcement System |
| Öğrenci No | 210601029 |
| Ad Soyad | Simel Yüksel |

---

## Lisans ve notlar

Bu proje üniversite final ödevi kapsamında eğitim amaçlı geliştirilmiştir. Gerçek SMS/e-posta entegrasyonu için `infrastructure` katmanına sağlayıcı adaptörleri eklenebilir; `domain` katmanı değiştirilmeden genişletilebilir.
