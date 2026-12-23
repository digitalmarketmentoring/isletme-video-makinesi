"""İşletme bilgilerini yerelde bir isteme dönüştürür."""
import argparse
import json
import os
from pathlib import Path
import random
import shutil
from string import Template
import time
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import uuid4

KOK = Path(__file__).resolve().parent
API = "https://api.heygen.com/v3/videos"
SEKTOR = {"berber": "berber", "restoran": "restoran", "güzellik": "guzellik",
          "guzellik": "guzellik", "market": "market", "inşaat": "insaat", "insaat": "insaat"}


class YonlendirmeYok(HTTPRedirectHandler):
    # API başlığını başka bir adrese taşımayız.
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def hazirla():
    yol = KOK / "isletme.json"
    if not yol.exists():
        raise ValueError("isletme.ornek.json dosyasını isletme.json adıyla kopyala.")
    bilgi = json.loads(yol.read_text(encoding="utf-8-sig"))
    if not isinstance(bilgi, dict):
        raise ValueError("İşletme dosyası örnekteki gibi süslü parantezle başlamalı.")
    for alan in ("isletme_adi", "sektor", "semt", "dil", "teklif", "yorum_kelimesi"):
        if not isinstance(bilgi.get(alan), str) or not bilgi[alan].strip():
            raise ValueError(f"{alan} alanını doldur.")
        bilgi[alan] = bilgi[alan].strip()
    ad = SEKTOR.get(bilgi["sektor"].lower())
    if not ad:
        raise ValueError("Sektör olarak berber, restoran, güzellik, market veya inşaat yaz.")
    konular = (KOK / "konular" / (ad + ".txt")).read_text(encoding="utf-8").splitlines()
    no = bilgi.get("konu_no", 0)
    if type(no) is not int or not 0 <= no <= len(konular):
        raise ValueError("konu_no için 0 ile 10 arasında tam sayı yaz.")
    konu = konular[no - 1] if no else random.choice(konular)
    sablon = (KOK / "istemler/senaryo.txt").read_text(encoding="utf-8")
    klasor = KOK / "uretim"
    klasor.mkdir(exist_ok=True)
    (klasor / "istem.txt").write_text(Template(sablon).substitute(bilgi, konu=konu),
                                      encoding="utf-8")
    print("Konu:", konu)
    print("Hazır: uretim/istem.txt")
    return klasor


def api(anahtar, veri=None, kimlik=""):
    adres = API + ("/" + quote(kimlik, safe="") if kimlik else "")
    govde = json.dumps(veri).encode() if veri is not None else None
    istek = Request(adres, data=govde, headers={"X-Api-Key": anahtar,
                    "Content-Type": "application/json", "Accept": "application/json"})
    with build_opener(YonlendirmeYok).open(istek, timeout=45) as yanit:
        sonuc = json.load(yanit)
    if not isinstance(sonuc, dict) or not isinstance(sonuc.get("data"), dict):
        raise ValueError("HeyGen yanıtı beklenen biçimde gelmedi. İş geçmişini kontrol et.")
    return sonuc["data"]


def indir(url, klasor):
    if not isinstance(url, str) or urlsplit(url).scheme != "https":
        raise ValueError("Güvenli video bağlantısı alınamadı.")
    hedef = klasor / ("video-" + uuid4().hex + ".mp4")
    gecici = hedef.with_suffix(".part")
    try:
        with build_opener().open(url, timeout=90) as kaynak, gecici.open("xb") as dosya:
            bas = kaynak.read(12)
            if bas[4:8] != b"ftyp":
                raise ValueError("İndirilen dosya MP4 biçiminde değil.")
            dosya.write(bas)
            shutil.copyfileobj(kaynak, dosya)
            boy = kaynak.headers.get("Content-Length")
            if boy and dosya.tell() != int(boy):
                raise ValueError("İndirme eksik kaldı.")
        gecici.rename(hedef)
    finally:
        gecici.unlink(missing_ok=True)
    print("İndirildi:", hedef.name, "· uretim klasöründe")


def video(klasor, anahtar):
    yol = KOK / "senaryo.txt"
    if not yol.is_file():
        raise ValueError("Onayladığın konuşmayı senaryo.txt dosyasına kaydet.")
    metin = yol.read_text(encoding="utf-8-sig").strip()
    avatar = os.getenv("HEYGEN_AVATAR_ID", "").strip()
    ses = os.getenv("HEYGEN_VOICE_ID", "").strip()
    if not metin or not avatar or not ses:
        raise ValueError("Konuşma metnini, HEYGEN_AVATAR_ID ve HEYGEN_VOICE_ID değerlerini kontrol et.")
    yanit = api(anahtar, {"type": "avatar", "avatar_id": avatar, "voice_id": ses,
                       "script": metin, "aspect_ratio": "9:16", "engine": {"type": "avatar_iv"}})
    kimlik = yanit.get("video_id") or yanit.get("id")
    if not isinstance(kimlik, str) or not kimlik:
        raise ValueError("İş numarası alınamadı. Tekrar denemeden önce HeyGen'i kontrol et.")
    print("HeyGen iş numarası:", kimlik, flush=True)
    son = time.monotonic() + 1200
    while time.monotonic() < son:
        durum = api(anahtar, kimlik=kimlik)
        if durum.get("status") == "completed":
            return indir(durum.get("video_url"), klasor)
        if durum.get("status") in ("failed", "cancelled", "canceled"):
            raise ValueError("Video üretilemedi. HeyGen iş geçmişine bak.")
        time.sleep(10)
    raise ValueError("Bekleme süresi doldu. İş devam edebilir. HeyGen'i kontrol et.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kuru", action="store_true", help="Yalnızca yerel istemi hazırla.")
    args = parser.parse_args()
    klasor = hazirla()
    if args.kuru:
        print("Kuru deneme tamamlandı. İnternet kullanılmadı.")
        return
    anahtar = os.getenv("HEYGEN_API_KEY", "").strip()
    if not anahtar:
        print("HeyGen anahtarı yok. Sadece istem hazırlandı.")
        return
    video(klasor, anahtar)


if __name__ == "__main__":
    try:
        main()
    except HTTPError as hata:
        raise SystemExit(f"HTTP hatası {hata.code}. Tekrar denemeden önce HeyGen iş geçmişine bak.")
    except json.JSONDecodeError:
        raise SystemExit("JSON okunamadı. Dosyadaki çift tırnakları ve virgülleri kontrol et.")
    except ValueError as hata:
        raise SystemExit(str(hata))
    except OSError:
        raise SystemExit("Dosya veya bağlantı hatası. Klasör izinlerini ve HeyGen iş geçmişini kontrol et.")
