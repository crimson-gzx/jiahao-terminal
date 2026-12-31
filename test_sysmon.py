"""Run with python3 -B test_sysmon.py. No network or third-party packages."""
import runpy
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

entry = Path(__file__).resolve().with_name("sysmon")
if not entry.is_file():
    entry = entry.with_name("sysmon.py")
app = runpy.run_path(str(entry))
Canvas = app["Canvas"]


class Regression(unittest.TestCase):
    def test_counter_deltas(self):
        percent = app["cpu_percent"]
        for idle in (0, 1, 50, 99, 100):
            self.assertEqual(percent((200, 500), (200 + idle, 600)), 100 - idle)
        for prev in (None, (200, 600), (400, 900)):
            self.assertIsNone(percent(prev, (200, 600)))

    def test_memory(self):
        raw = ("Mach Virtual Memory Statistics: (page size of 4096 bytes)\n"
               "Anonymous pages: 131072.\nPages wired down: 65536.\n"
               "Pages occupied by compressor: 65536.\nPages active: 128.")
        self.assertEqual(app["mac_memory"](raw), 1)
        self.assertEqual(app["mac_memory"](raw.replace("4096", "16384")), 4)
        self.assertIsNone(app["mac_memory"](""))

    def test_long_uptime(self):
        self.assertEqual(app["_format_uptime"](60 * 86400 + 3660), "60d 1h 1m")

    def test_keyboard(self):
        k = app["KeyDecoder"]()
        self.assertEqual(k.feed(b"\x1b", 0), [])
        self.assertEqual(k.feed(b"[1;5D\x1b[15~\x1bOP", .04), [])
        self.assertEqual(k.feed(b"\xe5", .1), [])
        self.assertEqual(k.feed(b"\x98\x89\x7f\r", .2), [("CHAR", "嘉"), ("BS",), ("ENTER",)])
        self.assertEqual(k.feed(b"\x1b\x1b", .3), [("ESC",), ("ESC",)])
        self.assertEqual(k.feed(b"\x1b", .4), [])
        self.assertEqual(k.feed(b"", .55), [("ESC",)])

    def test_diff(self):
        a, b = Canvas(3, 6), Canvas(3, 6)
        self.assertEqual(a.render_ansi(b), "")
        a.put(2, 3, "嘉豪")
        self.assertEqual(a.render_ansi(b), "\x1b[3;4H嘉")
        self.assertEqual(b.render_ansi(a), "\x1b[3;4H  ")
        self.assertIn("\x1b[2J", b.render_ansi(Canvas(2, 6)))
        self.assertEqual(app["clip"]("X\x1b\n豪", 3), "X豪")

    def test_peers(self):
        cls = app["TelemetryPoller"]
        p = cls.__new__(cls)
        p.private = False
        for win, row in [(False, "tcp6 0 0 ::1.81 2606:4700:4700::1111.443 ESTABLISHED"),
                         (True, "TCP [::1]:81 [2606:4700:4700::1111]:443 ESTABLISHED")]:
            with patch.dict(cls._poll_pub_peers.__globals__, IS_WIN=win):
                with patch("subprocess.check_output", return_value=row+"\n"+row):
                    self.assertEqual(p._poll_pub_peers(), ["[2606:4700:4700::1111]:443"])
                with patch("subprocess.check_output", return_value=row.replace("2606:4700:4700::1111","::1")):
                    self.assertEqual(p._poll_pub_peers(), [])
                with patch("subprocess.check_output", side_effect=OSError):
                    self.assertIsNone(p._poll_pub_peers())
        p.private = True
        with patch("subprocess.check_output") as cmd:
            self.assertEqual(p._poll_pub_peers(), [])
            cmd.assert_not_called()

    def test_demo(self):
        for win in (True, False):
            with patch.dict(app["build_command_library"].__globals__, IS_WIN=win), patch("subprocess.Popen") as proc:
                lib = app["build_command_library"]()
                self.assertEqual(len({cmd for cmd, _ in lib}), 50)
                self.assertTrue(all(rows and all(c in app["C"] for c, _ in rows) for _, rows in lib))
                proc.assert_not_called()

    def test_no_tty(self):
        result = subprocess.run([sys.executable, str(entry)], input=b"", check=False, capture_output=True, timeout=3)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"interactive terminal", result.stderr)
        self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
