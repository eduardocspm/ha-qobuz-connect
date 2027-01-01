import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "launcher", Path(__file__).resolve().parents[1] / "qobuz_pulse/launcher.py"
)
launcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(launcher)


class OptionsTests(unittest.TestCase):
    def test_defaults(self):
        env = launcher.player_environment({}, {"PULSE_SERVER": "unix:/run/audio"})
        self.assertEqual(env["QOBUZPROXY_DEVICE_NAME"], "Qobuz-HA")
        self.assertEqual(env["QOBUZPROXY_AUDIO_DEVICE"], "default")
        self.assertEqual(env["PULSE_SERVER"], "unix:/run/audio")
        self.assertEqual(env["QOBUZPROXY_DATA_DIR"], "/data")

    def test_custom_values(self):
        env = launcher.player_environment(
            {"device_name": "Qobuz-Cozinha", "audio_device": "pulse"}, {}
        )
        self.assertEqual(env["QOBUZPROXY_DEVICE_NAME"], "Qobuz-Cozinha")
        self.assertEqual(env["QOBUZPROXY_AUDIO_DEVICE"], "pulse")
        self.assertEqual(env["QOBUZPROXY_BACKEND"], "local")

    def test_invalid(self):
        for value in ("", " ", None, 42, "a\x00b"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                launcher.player_environment({"device_name": value}, {})

    def test_options_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "options.json"
            self.assertEqual(launcher.load_options(path), {})
            path.write_text(json.dumps({"device_name": "Test"}))
            self.assertEqual(launcher.load_options(path), {"device_name": "Test"})


if __name__ == "__main__":
    unittest.main()
