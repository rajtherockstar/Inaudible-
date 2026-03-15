# Inaudible

A Python app for **Raspberry Pi 5** (and localhost) that emits **ultrasonic frequencies** (20–24 kHz) so recording devices pick up an ultrasonic screech instead of clear speech, while remaining above typical human hearing.

## What it does

- **Web UI**: One button — **"Block all sounds"** — to start/stop ultrasound emission.
- **Backend**: Generates a continuous ultrasonic chirp (sweep) and plays it through the system audio output.
- **Testing**: Run on your Mac/PC first on localhost; then run the same app on the Pi and open the UI from another device on your network.

## Requirements

- **Python 3.8+**
- **Raspberry Pi 5** (or any machine with audio output for testing)
- **Audio**: 3.5 mm jack or HDMI audio on the Pi; built-in or external speakers on your computer for local testing.

## Quick start (localhost)

1. **Install dependencies** (auto-detect and install missing ones):

   ```bash
   cd Inaudible
   python install_dependencies.py
   ```

   Or manually:

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**:

   ```bash
   python app.py
   ```

3. Open **http://127.0.0.1:5000** in your browser and press **"Block all sounds"** to start/stop emission.

## Raspberry Pi 5 setup

1. **Clone/copy the project** to the Pi.

2. **Use a virtual environment** (recommended):

   ```bash
   cd Inaudible
   python3 -m venv venv
   source venv/bin/activate   # Linux/macOS
   ```

3. **Install dependencies**:

   ```bash
   python install_dependencies.py
   # or: pip install -r requirements.txt
   ```

4. **System audio (Pi)**  
   Ensure the Pi is using the correct output (3.5 mm or HDMI). You can select it in Raspberry Pi OS sound settings. The app uses the default output device.

5. **Run and allow network access** (so you can open the UI from a phone/laptop):

   ```bash
   python app.py --host 0.0.0.0 --port 5000
   ```

6. From another device on the same Wi‑Fi, open **http://&lt;PI_IP&gt;:5000** (e.g. `http://192.168.1.10:5000`) and use **"Block all sounds"**.

## Options

| Option   | Default     | Description                                      |
|----------|-------------|--------------------------------------------------|
| `--host` | `127.0.0.1` | Bind address (`0.0.0.0` for network access on Pi) |
| `--port` | `5000`      | Port number                                     |
| `--debug`| off         | Enable Flask debug mode                         |

## How the ultrasound works

- **Frequencies**: 20 kHz–24 kHz (above normal human hearing, but many phone/device mics still record them).
- **Effect**: Recordings may contain loud ultrasonic screech instead of clear conversation.
- **Output**: Uses the system default audio device; keep volume at a moderate level to avoid distortion and for comfort if any harmonics are audible.

## Safety and legality

- **Ultrasound**: Levels used here are moderate. Do not expose people or animals to very high sound pressure levels.
- **Use responsibly**: Only use in environments where you have permission to emit sound (e.g. your own home or office). Check local regulations regarding jamming or interfering with recording devices.

## Project layout

```
Inaudible/
├── app.py                  # Flask server and API
├── ultrasound_emitter.py   # Ultrasonic tone generation and playback
├── templates/
│   └── index.html          # Web UI
├── requirements.txt        # Python dependencies
├── install_dependencies.py # Auto-install missing dependencies
└── README.md               # This file
```

## Troubleshooting

- **"No module named 'sounddevice'"**  
  Run `python install_dependencies.py` or `pip install sounddevice`. On Raspberry Pi you may need system audio libraries, e.g. `sudo apt install libportaudio2`.

- **No sound on Pi**  
  Check Raspberry Pi OS sound output (3.5 mm vs HDMI) and volume. Test with a normal audio file first.

- **Can’t open UI from another device**  
  Start with `--host 0.0.0.0` and ensure no firewall is blocking port 5000.

- **Button does nothing**  
  Check the browser console and that the app is running; ensure you’re using the correct URL (e.g. Pi IP when using from another device).
