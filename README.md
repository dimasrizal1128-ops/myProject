# HELLO!

```text
                      ▄▄░▀▀▄                             
                      █  ▓█                              
  ▀▄▄▄▄▄▄▄▀▄▄▄▄▄▄▀    █░░▀█    ▀▄▄▄▄▄▄▄▀     ▄▀▀█▀▀█▀▄▄  
 ██▓██▀██▓██▒███▓██    ▀▀▀    ██▓██▀██▓██   █ ░▒█  ▒█▓█░ 
█▓▒▓ ▌ ▐ ▓▒▓█▌▐ ▓▒▓█ ▀█▒▓▒█▀ █▓▒▓     ▓▒▓█ █▒░▒░░  ▀░▀▀▀ 
█▒░▒▓   ▓▒░▒█  ▓▒░▒█  █▓█▓░  █▒░▒▓   ▓▒░▒█   ▀▀▀▀▀▄▄▄▄▄  
█░ ░▓   ▓░ ░█  ▓░ ░█  █ ░ ▒  █░ ░▓   ▓░ ░█  ▄▄▄▄▄  ▐░▓█▓█
██ ░░   ░░ ██  ░░ ██  █░▒░▓   █ ░▒ ▄ ▒░ █  ▐▓▒░░▒▄ ▄▒░ █▀
▄▄▀▄▄   ▄▄▀▄▄  ▄▄▀▄▄ ▄█■▀▀ ▄   ▀▄▄▄■▄▄▄▀     ▀▀▀▀▄▄▄▄▀   
```

> Hello! I am a developer from Indonesia. Try my lightweight text-based OS simulator project built from scratch in Python! Sorry, I'm still a beginner—I hope you like it!

---

## 🇬🇧 English Documentation

### ✨ Key Features
* **Virtual File System (`Disk.VhdskJ`)**: Stores virtual directories, files, shortcuts, and system configurations persistently in JSON format.
* **Smart File Overwrite**: Writing to an existing filename (`write`) automatically replaces the old content cleanly without creating duplicate files.
* **Built-in Registry Editor (`regedit`)**: Allows live inspection and modification of core system keys and directory paths.
* **Self-Healing BSOD (Auto-Recovery)**: If a fatal error or registry corruption occurs (`BlackScreenOfDeath`), the OS automatically formats and restores its system state from `kernel.py` without crashing out to Windows CMD.
* **External App Installer (`install`)**: Supports installing and running external `.py` scripts via `.json` manifests with custom terminal shortcuts.
* **Password Protection**: Built-in user login authentication (`passwd`).For new users, there is no password; just type anything or simply press Enter!.

### 🚀 How to Run
1. **Using the Standalone Executable (Windows)**
   * Download `MiOS.exe` from the `dist/` folder (or the **Releases** page).
   * Double-click `MiOS.exe` to boot. *(Note: If Windows SmartScreen appears, click **More info** → **Run anyway**).*
   * On first boot, leave the **password** blank and press **Enter**.
2. **Running from Python Source Code**
   * Ensure `main.py` and `kernel.py` are in the same folder, then run:
   * And please use Windows! Our `os.system` feature still relies on `cls`!
     ```bash
     python main.py
     ```

### ⌨️ Available Commands

| Command | Description | Example |
| :--- | :--- | :--- |
| `help` | Display all available system commands | `help` |
| `write <TEXT> <FILENAME>` | Create a new file or overwrite an existing file | `write Hello World note.txt` |
| `cat <FILENAME>` | Read and display the content of a file | `cat note.txt` |
| `mkdir <FOLDERNAME>` | Create a new directory inside the current path | `mkdir docs` |
| `cd <FULL_PATH>` | Navigate to another directory | `cd /home/etc/App` |
| `passwd <NEW_PASSWORD>` | Set or change the system login password | `passwd 1234` |
| `install <FILE.json>` | Install an external Python application and set a shortcut | `install calc.json` |
| `<shortcutName>` | Launch an installed application using its shortcut | `calc` |
| `regedit` | Open the system registry editor *(Advanced / Dangerous)* | `regedit` |
| `clear` | Clear the terminal screen | `clear` |
| `exit` | Shut down and exit MiOS | `exit` |
> [!WARNING]
> **PLEASE DO NOT EDIT ANYTHING IN `regedit`, OR YOUR ENTIRE APPLICATION DATA WILL BE LOST!**


---

## 🇮🇩 Dokumentasi Bahasa Indonesia

### ✨ Fitur Utama
* **Sistem File Virtual (`Disk.VhdskJ`)**: Menyimpan direktori, file virtual, *shortcut*, dan pengaturan sistem secara permanen.
* **Timpa File Otomatis (*Overwrite*)**: Menulis ke nama file yang sudah ada menggunakan `write` akan langsung menimpa isi lama tanpa membuat file ganda.
* **Editor Registri Bawaan (`regedit`)**: Memungkinkan melihat dan mengubah kunci sistem serta jalur direktori secara langsung.
* **BSOD Pemulihan Otomatis (*Self-Healing*)**: Jika terjadi kerusakan registri atau error fatal (`BlackScreenOfDeath`), sistem otomatis memformat ulang dan memulihkan kondisi pabrik dari `kernel.py` tanpa keluar ke CMD Windows.
* **Pemasang Aplikasi Eksternal (`install`)**: Mendukung instalasi skrip `.py` eksternal melalui file konfigurasi `.json` lengkap dengan *shortcut* perintahnya.
* **Keamanan Password**: Sistem login pengguna bawaan (`passwd`).untuk baru,tidak ada password,ketik apapun atau tekan enter saja!.
* > [!WARNING]
  > **dan tolong JANGAN MENGEDIT APAPUN DI `regedit` DARIPADA SELURUH DATA APLIKASI ITU HILANG**

### 🚀 Cara Menjalankan
1. **Menggunakan File `.exe` Mandiri (Windows)**
   * Unduh `MiOS.exe` dari folder `dist/` (atau halaman **Releases**).
   * Klik dua kali `MiOS.exe` untuk booting. *(Catatan: Jika muncul peringatan Windows SmartScreen, klik **More info** → **Run anyway**).*
   * Saat pertama kali masuk, kosongkan bagian **password** dan langsung tekan **Enter**.
2. **Menjalankan Langsung dari Kode Python**
   * Pastikan `main.py` dan `kernel.py` berada di satu folder, lalu jalankan:
     ```bash
     python main.py
     ```

---

### 📂 Project Structure
* `main.py` — Core OS shell, command parser, and BSOD recovery loop.
* `kernel.py` — System firmware, ASCII boot logo, and factory default backup.
* `dist/MiOS.exe` — Compiled standalone Windows executable.
## 📸 Screenshots

## 📸 Screenshots

### Preview 1
![MiOS Preview 1](Cuplikan%20layar%202026-12-22%20145344.png)

### Preview 2
![MiOS Preview 2](Cuplikan%20layar%202026-12-22%20145444.png)
