# Kursor

[English](README.md) | [ภาษาไทย](README.th.md)

โปรแกรมควบคุมเมาส์ด้วยคีย์บอร์ดสำหรับ Windows พร้อมหน้าต่างตั้งค่า กดคีย์เปิดใช้งานค้างไว้ แล้วใช้คีย์บอร์ดขยับเคอร์เซอร์ คลิก และเลื่อนหน้าจอได้ — คีย์ควบคุมจะถูกบล็อกไว้ จึงไม่ไปพิมพ์ลงในแอปอื่น

## ความต้องการ

- Windows 10/11 (ตัวควบคุมใช้ Windows low-level keyboard hook)
- Python 3.10+ (ทดสอบบน 3.14)

## ติดตั้งผ่านเทอร์มินัล

แนะนำให้ใช้ virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install .
kursor
```

คำสั่ง `pip install .` จะติดตั้งคำสั่ง `kursor` พร้อมแพ็กเกจ `pynput`, `pystray` และ `pillow` หากไม่มีอินเทอร์เน็ตและมีเครื่องมือ build อยู่ใน venv แล้ว ให้ใช้ `.venv\Scripts\python -m pip install --no-build-isolation .`

หากต้องการติดตั้งสำหรับผู้ใช้ทั้งเครื่อง: `python -m pip install --user .` (ต้องเพิ่ม `%APPDATA%\Python\Python3xx\Scripts` ลงใน PATH ด้วย)

### รันจากโฟลเดอร์ซอร์สโค้ด

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
```

จะเปิดหน้าต่าง **Kursor settings** และเริ่มตัวควบคุมอัตโนมัติ การเปลี่ยนแปลงจะมีผลหลังกด **Save & start**

หากต้องการรันเฉพาะตัวควบคุมแบบไม่มีหน้าต่าง (ใช้ดูข้อผิดพลาดตอนเริ่มต้น):

```powershell
kursor --controller
# หรือเมื่อรันจากซอร์สโค้ด:
.venv\Scripts\python main.py --controller
```

คำสั่ง `python -m kursor` ก็เปิดหน้าต่างตั้งค่าได้เช่นกัน

## คีย์เริ่มต้น

| การทำงาน | คีย์ |
| --- | --- |
| เปิดใช้งาน (กดค้าง) | Right Alt |
| หยุดฉุกเฉิน | End |
| ขยับเคอร์เซอร์ ขึ้น / ลง / ซ้าย / ขวา | I / K / J / L |
| คลิกซ้าย / คลิกขวา | N / M |
| เลื่อนหน้าจอ ขึ้น / ลง | P / `;` |

เปลี่ยนคีย์ได้ทั้งหมดในหน้าต่างตั้งค่า คลิกปุ่มคีย์แล้วกดคีย์ใหม่ หากคีย์นั้นถูกใช้งานอยู่แล้ว ระบบจะสลับคีย์ทั้งสองให้โดยอัตโนมัติ มีคีย์เลย์เอาต์สำเร็จรูป (IJKL, WASD, Vim HJKL, Arrow keys) และสามารถบันทึกเลย์เอาต์เองได้

## การตั้งค่า (`config.json`)

ตำแหน่งของ `config.json` ขึ้นอยู่กับวิธีที่รัน Kursor:

- ติดตั้งด้วย `pip install .`: `%USERPROFILE%\Kursor\config.json` (โฟลเดอร์ปกติที่มองเห็นได้ในโฟลเดอร์ผู้ใช้)
- รันไฟล์ exe ที่ build ไว้ (`dist/main.exe`): อยู่ในโฟลเดอร์เดียวกับ `main.exe`
- รันจากซอร์สโค้ด: อยู่ข้าง ๆ `main.py`

หน้าต่างตั้งค่าจะแสดงพาธเต็ม และมีปุ่ม **Show config file** ที่จะเปิดโฟลเดอร์พร้อมเลือกไฟล์ `config.json` ให้ ระบบจะสร้างไฟล์พร้อมค่าเริ่มต้นให้หากยังไม่มี

| ฟิลด์ | ความหมาย |
| --- | --- |
| `activation_key`, `emergency_stop_key` | คีย์กดค้างเพื่อเปิดใช้งาน และคีย์หยุดฉุกเฉิน |
| `movement_keys` | ชื่อคีย์ `up`, `down`, `left`, `right` |
| `left_click_key`, `right_click_key` | คีย์สำหรับคลิกซ้าย / คลิกขวา |
| `scroll_up_key`, `scroll_down_key` | คีย์สำหรับเลื่อนหน้าจอขึ้น / ลง |
| `speed` | ความเร็วสูงสุดของเคอร์เซอร์ (พิกเซล/วินาที) |
| `acceleration`, `direction_change_braking` | อัตราเร่ง และอัตราเบรกเมื่อเปลี่ยนทิศทางหรือหยุด |
| `inertia_enabled`, `inertia_deceleration` | เปิด/ปิดการไหลต่อเมื่อปล่อยคีย์ และอัตราชังของการไหลต่อ |
| `diagonal_normalization` | ให้ความเร็วแนวทะแยงเท่ากับแนวตรง |
| `scroll_speed`, `scroll_interval` | จำนวนบรรทัดต่อครั้ง และวินาทีระหว่างแต่ละครั้ง |
| `debug` | พิมพ์ผลการบล็อก/ปล่อยผ่านของคีย์ (เห็นเฉพาะในเทอร์มินัล) |

ชื่อคีย์ที่รองรับ: `a`–`z`, `0`–`9`, `; = , - . / \` [ \ ] '`, `backspace`, `tab`, `enter`, `esc`, `space`, `page_up`, `page_down`, `end`, `home`, ปุ่มลูกศร, `insert`, `delete`, `caps_lock`, `cmd`/`cmd_l`/`cmd_r`, `menu`, `shift_l`/`shift_r`, `ctrl_l`/`ctrl_r`, `alt_l`/`alt_r` และ `f1`–`f24`

## System Tray

ปุ่ม **Minimize to tray** ใช้ `pystray` และ `pillow` (ติดตั้งอัตโนมัติโดย `pip install .` และระบุไว้ใน `requirements.txt`) เมื่อย่อลงถาด ตัวควบคุมยังทำงานต่อได้

## สร้างไฟล์ Executable แบบ Standalone

```powershell
.venv\Scripts\python -m PyInstaller --noconfirm main.spec
```

`dist/main.exe` เป็นไฟล์เดียว (one-file build) ให้จัดส่งพร้อม `config.json` ในโฟลเดอร์เดียวกัน — โปรแกรมจะอ่านและเขียน `config.json` จากโฟลเดอร์ที่มีไฟล์ exe และจะสร้างค่าเริ่มต้นให้หากยังไม่มีไฟล์

## แก้ปัญหาที่พบบ่อย

- **ขึ้นว่า "The controller stopped right after starting"**: หน้าต่างตั้งค่าไม่แสดงผลลัพธ์ของตัวควบคุม ให้รัน `kursor --controller` (หรือ `.venv\Scripts\python main.py --controller`) ในเทอร์มินัลเพื่อดูข้อผิดพลาดจริง
- **คีย์ไม่ถูกบล็อก / กดคีย์เปิดใช้งานแล้วไม่ทำงาน**: ตรวจสอบว่าไม่มีโปรแกรมอื่นดักคีย์บอร์ดอยู่ และตรวจว่าคีย์ควบคุมทั้งหมดไม่ซ้ำกัน
- **รันได้เฉพาะบน Windows**: ตัวควบคุมต้องการ `win32` สำหรับ `WH_KEYBOARD_LL`
- **ถอนการติดตั้ง**: `.venv\Scripts\python -m pip uninstall kursor` และลบโฟลเดอร์ `%USERPROFILE%\Kursor` หากไม่ต้องการเก็บการตั้งค่า
