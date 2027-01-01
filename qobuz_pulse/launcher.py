"""Map Supervisor options to the upstream player's existing environment variables."""
import json
import os
from pathlib import Path
import subprocess


def load_options(path=Path("/data/options.json")):
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as file:
        options = json.load(file)
    if not isinstance(options, dict):
        raise ValueError("Options must be a JSON object")
    return options


def player_environment(options, base):
    env = dict(base)
    for option, variable, default in (
        ("device_name", "QOBUZPROXY_DEVICE_NAME", "Qobuz-HA"),
        ("audio_device", "QOBUZPROXY_AUDIO_DEVICE", "default"),
    ):
        value = options.get(option, env.get(variable, default))
        if not isinstance(value, str) or not value.strip() or "\x00" in value:
            raise ValueError(f"{option} must be a non-empty string")
        env[variable] = value.strip()
    env["QOBUZPROXY_DATA_DIR"] = "/data"
    env["QOBUZPROXY_BACKEND"] = "local"
    env["QOBUZPROXY_LOCAL_AUDIO_UI"] = "true"
    return env


def main():
    options = load_options()
    env = player_environment(options, os.environ)
    if options.get("diagnostics", False) is True:
        for label, command in (
            ("PulseAudio", ["pactl", "info"]),
            ("Audio outputs", ["pactl", "list", "short", "sinks"]),
            ("ALSA devices", ["aplay", "-L"]),
            ("PortAudio devices", ["python", "-m", "sounddevice"]),
        ):
            print(f"=== {label} ===", flush=True)
            try:
                subprocess.run(command, env=env, check=False, timeout=10)
            except (OSError, subprocess.TimeoutExpired) as exc:
                print(f"Diagnostic unavailable: {exc}", flush=True)
    print("Starting Qobuz Proxy (local audio)", flush=True)
    os.execvpe("qobuz-proxy", ["qobuz-proxy"], env)


if __name__ == "__main__":
    main()
