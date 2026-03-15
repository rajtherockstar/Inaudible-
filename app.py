"""
Inaudible — Ultrasound jamming app for Raspberry Pi 5 (and localhost).
Web UI with "Block All Sounds" to start/stop emitting ultrasonic frequencies.
"""

import sys

from flask import Flask, render_template, jsonify, request

# Add project root for imports
sys.path.insert(0, ".")  # noqa: E402

from ultrasound_emitter import start_emitting, stop_emitting, is_emitting

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/block", methods=["POST"])
def block():
    """Start emitting ultrasound."""
    ok = start_emitting()
    return jsonify({"success": ok, "emitting": is_emitting()})


@app.route("/api/unblock", methods=["POST"])
def unblock():
    """Stop emitting ultrasound."""
    stop_emitting()
    return jsonify({"success": True, "emitting": False})


@app.route("/api/status", methods=["GET"])
def status():
    """Get current emission status."""
    return jsonify({"emitting": is_emitting()})


@app.route("/api/toggle", methods=["POST"])
def toggle():
    """Toggle block on/off. Body: optional JSON { \"block\": true|false }."""
    if is_emitting():
        stop_emitting()
        return jsonify({"success": True, "emitting": False})
    ok = start_emitting()
    return jsonify({"success": ok, "emitting": is_emitting()})


def main():
    import argparse
    p = argparse.ArgumentParser(description="Inaudible — Ultrasound jamming app")
    p.add_argument("--host", default="127.0.0.1", help="Bind host (0.0.0.0 for Pi network access)")
    p.add_argument("--port", type=int, default=5000, help="Port")
    p.add_argument("--debug", action="store_true", help="Flask debug mode")
    args = p.parse_args()
    app.run(host=args.host, port=args.port, debug=args.debug, threaded=True)


if __name__ == "__main__":
    main()
