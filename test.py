"""Ağsız deneme. Gerçek ayarlara ve üretim dosyalarına dokunmaz."""
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

sys.dont_write_bytecode = True
import makine

KOK = Path(__file__).resolve().parent
KORUMA = """
import runpy, sys
def engelle(olay, args):
    if olay.startswith("socket.") or olay == "urllib.Request":
        raise AssertionError("Ağ isteği engellendi")
sys.addaudithook(engelle)
sys.argv[0] = "makine.py"
runpy.run_path("makine.py", run_name="__main__")
"""


def dene():
    with tempfile.TemporaryDirectory(dir=KOK) as dizin:
        yer = Path(dizin)
        for ad in ("konular", "istemler"):
            shutil.copytree(KOK / ad, yer / ad)
        shutil.copy(KOK / "makine.py", yer)
        bilgi = json.loads((KOK / "isletme.ornek.json").read_text(encoding="utf-8"))
        ayar = yer / "isletme.json"
        (yer / "senaryo.txt").write_text("Deneme konuşması.", encoding="utf-8")
        ortam = {k: v for k, v in os.environ.items() if not k.startswith("HEYGEN_")}
        ortam["PYTHONUTF8"] = "1"

        def calistir(*args):
            return subprocess.run([sys.executable, "-B", "-c", KORUMA, *args], cwd=yer,
                                  env=ortam, capture_output=True, encoding="utf-8", timeout=15)

        assert calistir("--kuru").returncode != 0
        ayar.write_text(json.dumps(bilgi), encoding="utf-8")
        assert "Sadece istem" in calistir().stdout
        for ad in ("API_KEY", "AVATAR_ID", "VOICE_ID"):
            ortam["HEYGEN_" + ad] = os.urandom(12).hex()
        ilk = calistir("--kuru")
        assert ilk.returncode == 0, ilk.stderr
        print(ilk.stdout.strip())
        for sektor in ("berber", "restoran", "güzellik", "market", "inşaat"):
            yol = yer / "konular" / (makine.SEKTOR[sektor] + ".txt")
            satirlar = yol.read_text(encoding="utf-8").splitlines()
            assert len(set(satirlar)) == len(satirlar) == 10 and all(satirlar)
            for no, konu in enumerate(satirlar, 1):
                bilgi.update(sektor=sektor, konu_no=no)
                ayar.write_text(json.dumps(bilgi), encoding="utf-8")
                sonuc = calistir("--kuru")
                assert sonuc.returncode == 0, sonuc.stderr
                istem = (yer / "uretim/istem.txt").read_text(encoding="utf-8")
                assert konu in istem and all(v in istem for v in bilgi.values() if isinstance(v, str))
        assert not list(yer.rglob("*.mp4"))
        print("Geçti · 5 sektör, 50 konu, tüm alanlar ve ağ engeli.")
        bilgi["konu_no"] = 11
        ayar.write_text(json.dumps(bilgi), encoding="utf-8")
        assert calistir("--kuru").returncode != 0
        print("Geçti · Eksik ayar, anahtarsız çalışma ve hatalı konu numarası.")

        cevaplar = [b'{"data":{"video_id":"deneme"}}', b'{"data":{"status":"processing"}}',
                    b'{"data":{"status":"completed","video_url":"https://example.invalid/v.mp4"}}',
                    b'\x00\x00\x00\x18ftypisom']
        istekler = []

        def yanit(istek, timeout):
            istekler.append(istek)
            dosya = io.BytesIO(cevaplar[len(istekler) - 1])
            dosya.headers = {}
            return dosya

        with patch.object(makine, "KOK", yer), patch.dict(os.environ, ortam, clear=True), \
                patch.object(makine, "build_opener") as acici, patch("time.sleep"), \
                patch("sys.stdout", new_callable=io.StringIO):
            acici.return_value.open.side_effect = yanit
            makine.video(yer, ortam["HEYGEN_API_KEY"])
        assert istekler[0].get_method() == "POST" and istekler[0].full_url == makine.API
        assert json.loads(istekler[0].data)["script"] == "Deneme konuşması."
        assert istekler[1].full_url == istekler[2].full_url == makine.API + "/deneme"
        assert istekler[3] == "https://example.invalid/v.mp4"
        assert next(yer.glob("*.mp4")).read_bytes() == cevaplar[-1]
        print("Geçti · HeyGen v3 istek, bekleme ve indirme akışı örnek yanıtlarla sınandı.")
        print("Canlı API çağrısı, ödeme veya yayın yapılmadı.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Testi -O olmadan çalıştır.")
    dene()
