from flask import Flask, jsonify, send_from_directory, request
from pathlib import Path
import argparse
import os
import socket
import random

app = Flask(__name__)


@app.route("/")
def serve_smoke_test():
    base_dir = Path(__file__).resolve().parent
    return send_from_directory(base_dir, "test_index.html")


@app.route("/api/health")
def health_check():
    response = {"status": "ok"}
    return jsonify(response)


def find_free_port():
    # Try to find a free port by binding to port 0
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Carpool API Flask server.")
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Host to listen on (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port to listen on (default: env PREVIEW_SERVER_PORT or PORT or random free port)",
    )
    args = parser.parse_args()

    # Determine port precedence: CLI arg > PREVIEW_SERVER_PORT > PORT > random free port
    port = (
        args.port
        or int(os.environ.get("PREVIEW_SERVER_PORT", 0))
        or int(os.environ.get("PORT", 0))
        or find_free_port()
    )

    app.run(host=args.host, port=port, debug=True)