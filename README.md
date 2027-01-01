# Qobuz Connect for Home Assistant

An unofficial community app packaging [qobuz-proxy](https://github.com/leolobato/qobuz-proxy) v1.8.0 by Leo Lobato. It exposes a Qobuz Connect endpoint and sends local audio to the Home Assistant audio service (PulseAudio via ALSA/PortAudio).

**Status:** preview. The original local app was tested on an Intel/AMD HAOS system with a USB Burr-Brown DAC. This reorganized package has not been tested on HAOS or ARM64. Neither Qobuz nor Home Assistant endorses it. A valid Qobuz account/subscription is required.

## Installation

1. In Home Assistant OS, open Settings → Apps → Install app → menu → Repositories.
2. Add `https://github.com/eduardocspm/ha-qobuz-connect`. Install **Qobuz Connect (Community)**.
3. Configure the player name and leave the audio device at `default`. Start the app.
4. Open its web UI and authenticate with Qobuz. Select the new player in the Qobuz app.

Do not run this alongside another qobuz-proxy on the same host; they use the same ports. Stop the old local app before testing the community package. Keep it installed until the new app is proven.

See [DOCS.md](qobuz_pulse/DOCS.md) for security, backups and troubleshooting. See [Português](README.pt.md) for Portuguese instructions.

## License

MIT for this packaging (see [LICENSE](LICENSE)). Upstream attribution is in [NOTICE.md](NOTICE.md).
