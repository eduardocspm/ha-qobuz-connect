# Configuration and use

Stop any existing qobuz-proxy app on the host before starting this one. This package uses host networking and the upstream ports 8689 (web UI) and 8690 (HTTP playback server).

- **Player name:** the name shown to Qobuz clients.
- **Audio device:** use `default` for Supervisor's ALSA-to-PulseAudio output. Other device names may be system-specific.
- **Audio diagnostics:** prints audio device details at startup; keep off unless troubleshooting.

Start the app, open its web UI, sign into Qobuz, and choose the endpoint from the official Qobuz client. Make sure the mobile device and HA host can discover/reach each other. Do not expose the HTTP ports to the Internet or untrusted networks; this is a LAN service and host networking is not isolation. Use trusted LAN devices and firewall rules appropriate to your network.

The app uses Supervisor's audio service without direct USB passthrough or Docker privileges. Other local players may use the same sink; simultaneous playback and volume behavior depend on PulseAudio. Hi-res source formats do not guarantee bit-perfect playback or native sample rates through PulseAudio.

## Persistence and backup

The upstream data directory is `/data`, persistent across normal app restarts. Include this app in Home Assistant backups. Backup files may contain account credentials; store them securely. The local app and repository app have different Supervisor IDs and separate data; authenticate freshly in the new app instead of copying credentials.

## Troubleshooting

If no sound, enable audio diagnostics and restart the app. Check the default sink, the selected audio output in Home Assistant, the player volume and DAC connection. If the web UI is unreachable, ensure another service is not occupying the ports. Disable diagnostics again afterwards.

## Support

Preview packaging, not an official Qobuz or Home Assistant integration. ARM64 and the new UI options need hardware testing. This is a playback endpoint, not a Home Assistant media_player entity. Upstream: https://github.com/leolobato/qobuz-proxy.
