"""
Ultrasound emitter module for Inaudible.
Generates ultrasonic frequencies (20–24 kHz) designed to be picked up by
recording device microphones while being above typical human hearing.
"""

import threading
import time
import numpy as np

# Lazy import so we can check deps before running
_sounddevice = None
_sd = None


def _get_sounddevice():
    global _sounddevice, _sd
    if _sd is None:
        try:
            import sounddevice as _sounddevice
            _sd = _sounddevice
        except ImportError:
            raise ImportError(
                "sounddevice is required. Run: pip install sounddevice"
            )
    return _sd


# Sample rate must be ≥ 2× max frequency (Nyquist). 48 kHz allows up to 24 kHz.
SAMPLE_RATE = 48000
# Frequencies in Hz: just above human hearing, often still captured by mics
FREQ_LOW = 20000
FREQ_HIGH = 24000
# Sweep duration in seconds (then repeat)
SWEEP_DURATION = 0.5
# Output volume (0.0–1.0). Keep moderate to avoid distortion.
VOLUME = 0.4

_stop_event = threading.Event()
_play_thread = None


def _generate_sweep(num_samples: int) -> np.ndarray:
    """Generate one sweep from FREQ_LOW to FREQ_HIGH (chirp)."""
    t = np.linspace(0, SWEEP_DURATION, num_samples, dtype=np.float32)
    # Linear chirp: f(t) = f0 + (f1 - f0) * t / T
    phase = 2 * np.pi * (
        FREQ_LOW * t
        + (FREQ_HIGH - FREQ_LOW) * t * t / (2 * SWEEP_DURATION)
    )
    return (VOLUME * np.sin(phase)).astype(np.float32)


def _play_loop():
    """Run in background thread: play ultrasonic sweep in a loop until stopped."""
    sd = _get_sounddevice()
    num_samples = int(SAMPLE_RATE * SWEEP_DURATION)
    chunk = _generate_sweep(num_samples)

    while not _stop_event.is_set():
        try:
            sd.play(chunk, samplerate=SAMPLE_RATE, blocking=False)
            # Wait for playback to finish or for stop signal
            chunk_duration = num_samples / SAMPLE_RATE
            if _stop_event.wait(timeout=chunk_duration):
                break
        except Exception:
            break
    try:
        sd.stop()
    except Exception:
        pass


def start_emitting() -> bool:
    """Start emitting ultrasound in a background thread. Returns True if started."""
    global _play_thread
    _stop_event.clear()
    if _play_thread is not None and _play_thread.is_alive():
        return True
    try:
        _play_thread = threading.Thread(target=_play_loop, daemon=True)
        _play_thread.start()
        return True
    except Exception:
        return False


def stop_emitting() -> None:
    """Stop the ultrasound emission."""
    _stop_event.set()
    if _play_thread is not None:
        _play_thread.join(timeout=2.0)


def is_emitting() -> bool:
    """Return True if ultrasound is currently being emitted."""
    return _play_thread is not None and _play_thread.is_alive() and not _stop_event.is_set()
