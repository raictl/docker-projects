
from flask import Flask, jsonify
import os
import time
import threading

app = Flask(__name__)


def read_file(path):
    try:
        with open(path, "r") as file:
            return file.read().strip()
    except (OSError, ValueError):
        return "Unavailable"


def get_memory_usage():
    status = read_file("/proc/self/status")

    for line in status.splitlines():
        if line.startswith("VmRSS:"):
            return line

    return "Unavailable"


@app.route("/")
def home():
    return jsonify({
        "application": "Docker Resource Management Lab",
        "status": "running",
        "message": "Welcome to the resource monitoring lab"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/resources")
def resources():
    return jsonify({
        "hostname": os.uname().nodename,
        "process_id": os.getpid(),
        "memory_usage": get_memory_usage(),
        "cpu_quota": read_file("/sys/fs/cgroup/cpu.max"),
        "memory_limit": read_file("/sys/fs/cgroup/memory.max"),
        "process_count": sum(
    entry.name.isdigit() for entry in os.scandir("/proc")
)
    })


@app.route("/cpu-test")
def cpu_test():
    duration = 5
    end_time = time.time() + duration

    result = 0

    while time.time() < end_time:
        result += 1

    return jsonify({
        "test": "CPU workload",
        "duration_seconds": duration,
        "iterations": result
    })


@app.route("/memory-test")
def memory_test():
    # Allocate a bounded 16 MiB test workload.
    data = bytearray(16 * 1024 * 1024)

    return jsonify({
        "test": "memory workload",
        "allocated_mib": 16,
        "status": "completed"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

