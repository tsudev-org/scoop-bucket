"""Ca chen ma vao du lieu lay tu Release (phieu LO-0009): python3 -m unittest discover -s tools -p 'test_*.py'"""
import unittest

from catalog import kiem_manifest

URL = "https://github.com/tsumind-org/x/releases/download/v26.12.0401/x_26.12.0401_windows-x64.zip"
BAM = "a" * 64


def mau(**doi) -> dict:
    return {"version": "26.12.0401", "url": URL, "hash": BAM, **doi}


class KiemManifest(unittest.TestCase):
    def bi_chan(self, m: dict) -> None:
        with self.assertRaises(SystemExit):
            kiem_manifest("x", m)

    def test_hop_le(self):
        kiem_manifest("x", mau())
        kiem_manifest("x", mau(version="2.4.1-vn.1", url=URL + "#/x.exe"))
        kiem_manifest("x", {"version": "1.0", "architecture": {"64bit": {"url": [URL, URL], "hash": [BAM, BAM]}}})

    def test_version_chen_ma(self):
        for v in ("", "v1.0", '1.0"; calc', "1.0$(calc)", "1.0`calc`", "1.0/../x", "1.0 x", "1.0\n", "1" * 65, None):
            with self.subTest(v=v):
                self.bi_chan(mau(version=v))

    def test_hash_sai(self):
        for h in ("", "a" * 63, "a" * 65, "A" * 64, "g" * 64, BAM + "\n", "sha256:" + BAM, "md5:" + "a" * 32):
            with self.subTest(h=h):
                self.bi_chan(mau(hash=h))

    def test_url_chen_ma(self):
        for u in ("http" + URL[5:], "https://evil.example/x.zip", URL + '"; calc', URL + "?a=1", URL + "#/../x.exe", URL + "\n"):
            with self.subTest(u=u):
                self.bi_chan(mau(url=u))

    def test_kien_truc_va_so_luong(self):
        self.bi_chan({"version": "1.0", "architecture": {"64bit": {"url": URL, "hash": "x"}}})
        self.bi_chan(mau(url=[URL, URL]))


if __name__ == "__main__":
    unittest.main()
