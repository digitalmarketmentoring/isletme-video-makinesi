# İşletme video makinesi

Dükkânında en sık duyduğun sorulardan birini kısa bir videoya dönüştür. Program sektörüne göre bir konu seçer ve ChatGPT ya da Claude’a yapıştıracağın metni hazırlar. Bu metne **istem** diyoruz.

İlk deneme ücretsiz ve çevrimdışı. Konuşmayı kendin çekebilirsin. İstersen HeyGen’deki dijital ikizine okutabilir, videoyu bilgisayarına indirebilirsin. Program paylaşım yapmaz, müşteriye mesaj göndermez.

Bilgisayarla uğraşmak istemiyorsan [ücretsiz PDF rehber](https://okyanusi.com/londra-isletme/) yeter.

## 5 adımda kurulum ve ilk metin

1. **Klasörü aç.** ZIP aldıysan önce tümünü çıkar. İçinde `makine.py` gördüğün klasörde kal.
2. **Python’u kur.** [Python’un resmî indirme sayfasından](https://www.python.org/downloads/) güncel Python 3 sürümünü kur. En az 3.9 kullan. Windows’ta görünürse “Add Python to PATH” kutusunu işaretle. Başka paket gerekmez.
3. **İşletmeni yaz.** `isletme.ornek.json` dosyasını çoğalt. Kopyanın adı tam olarak `isletme.json` olsun. Not Defteri veya düz metin modunda TextEdit ile aç. Köşeli parantezleri de silerek adını ve semtini yaz. Çift tırnakları ve virgülleri koru. Sektör için `berber`, `restoran`, `güzellik`, `market` veya `inşaat` yaz. Dil, gerçek teklif ve yorum kelimesini düzenle. `konu_no` listesindeki satırı seçer. 1–10 arasından bir sayı yaz. Rastgele seçim için 0 yaz. UTF-8 biçiminde kaydet.
4. **Ücretsiz dene.** Windows’ta klasörün adres çubuğuna `powershell` yazıp Enter’a bas. Açılan pencereye `py makine.py --kuru` yaz. Mac’te Finder’da klasöre sağ tıkla, Servisler → Klasörde Yeni Terminal’i seç. `python3 makine.py --kuru` yaz. Enter’a bas. Ekranda konu ve dosya adı çıkar.
5. **Konuşmayı hazırla.** `uretim/istem.txt` içindeki her şeyi kopyala. [ChatGPT](https://chatgpt.com/) veya [Claude](https://claude.ai/) sohbetine yapıştır. Yanıtı sesli oku. Teklifi ve yorum kelimesini kontrol et. Sadece okunacak sözleri `makine.py` yanına `senaryo.txt` adıyla düz metin olarak kaydet. Her yeni konuda bu dosyayı kendin yenile.

Örnekteki berber konusu için müşteriye istediği kesimin önden ve yandan fotoğrafını getirmesini anlatabilirsin. Kapanış örneği “Randevu bağlantısını istersen yoruma RANDEVU yaz.” Bu sözü kullanmadan önce [Instagram mesaj akışını](manychat/KURULUM.md) hazırla.

## Ne kadar tutar?

23 Aralık 2026’da kontrol edilen fiyatlar ABD dolarıdır. Ödemeden önce hesabındaki tutara bak.

| Ne kullanıyorsun? | Maliyet |
|---|---|
| Bu klasör ve kuru deneme | 0 $. Hesap ve kart gerekmez. |
| Senaryo | [ChatGPT](https://chatgpt.com/pricing/) ve [Claude](https://claude.com/pricing) ücretsiz plan sunuyor. Kullanım sınırları var. |
| İsteğe bağlı HeyGen API | [Resmî ücret tablosunda](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained) Avatar IV ile Digital Twin dakikası 4,83 $. Üretilen saniyeye göre hesaplanır. 30 saniye yaklaşık 2,42 $. En düşük bakiye yüklemesi 5 $. Bu hesap hazır bir dijital ikiz içindir. |
| İsteğe bağlı Instagram otomasyonu | [Manychat Free](https://manychat.com/pricing) 0 $. Hesabındaki özellik ve kişi sınırlarına bak. |

## İsteğe bağlı ücretli video

**Anahtar tanımlıyken komutu `--kuru` olmadan çalıştırmak ücretli üretim başlatabilir.** Önce `senaryo.txt` dosyasını yeniden oku. İstem veya sahne talimatı koyma. Her çalıştırma yeni bir iş açabilir.

[HeyGen anahtar ekranından](https://platform.heygen.com/api-keys) erişimini kontrol et. [Dijital ikiz rehberinde](https://developers.heygen.com/docs/generate-avatar-video) anlatıldığı gibi Avatar IV destekleyen kendi görünümünün `id` değerini ve diline uygun sesin `voice_id` değerini bul. Görünüm için `GET /v3/avatars/looks?avatar_type=digital_twin`, ses için `GET /v3/models/audio/voices` kullanılır. Grup numarası yerine görünüm numarasını al.

Aşağıdaki komutları aynı pencerede sırayla çalıştır. Sorulduğunda değerleri gir. Anahtar ekranda görünmez. Dosyaya, sohbete veya komut satırına açık olarak yazma.

**Mac · zsh**
```sh
read "HEYGEN_AVATAR_ID?Görünüm numarası: "
read "HEYGEN_VOICE_ID?Ses numarası: "
read -s "HEYGEN_API_KEY?HeyGen anahtarı: "
export HEYGEN_AVATAR_ID HEYGEN_VOICE_ID HEYGEN_API_KEY
python3 makine.py
unset HEYGEN_API_KEY HEYGEN_AVATAR_ID HEYGEN_VOICE_ID
```

**Windows · PowerShell**
```powershell
$env:HEYGEN_AVATAR_ID = Read-Host "Görünüm numarası"
$env:HEYGEN_VOICE_ID = Read-Host "Ses numarası"
$gizli = Read-Host "HeyGen anahtarı" -AsSecureString
$env:HEYGEN_API_KEY = [System.Net.NetworkCredential]::new("", $gizli).Password
try { py makine.py } finally { Remove-Item Env:HEYGEN_API_KEY; Remove-Variable gizli }
```

İş numarasını sakla. Program [videoyu ister](https://developers.heygen.com/docs/reference/create-video), [durumunu izler](https://developers.heygen.com/docs/reference/get-video) ve hazır olunca dikey MP4 dosyasını `uretim` klasörüne indirir. Bekleme yaklaşık 20 dakikayı aşarsa veya bağlantı koparsa önce HeyGen’de işi kontrol et. Tekrar çalıştırmak ikinci kez ücret doğurabilir.

## Sık sorulanlar

**Anahtar olmadan çalışır mı?** Evet. Yalnızca istem hazırlanır. `--kuru` kullanırsan anahtar olsa da program internete çıkmaz.

**Dosya bulunamadı diyor.** Komutu `makine.py` ile aynı klasörde çalıştır. Dosya uzantılarını görünür yap. `isletme.json.txt` yazıyorsa sondaki `.txt` kısmını kaldır.

**Yeni konu nasıl seçerim?** `konular` içindeki sektör dosyasına bak. `konu_no` değerini değiştir ve kuru denemeyi tekrarla. Önceki istemin üzerine yazılır. Önceki videolar korunur.

**Müşteri gelir mi?** Müşteri, randevu veya kazanç garantisi yok. Videonun doğruluğunu, sesini ve bağlantını kendin kontrol et.

**Nasıl sınarım?** Mac’te `python3 test.py`, Windows’ta `py test.py` çalıştır. [SONUC](SONUC) dosyası çevrimdışı test kaydıdır. Canlı üretim denenmedi.

## Danışmanlık ve satış ortaklığı

[Akın Yılmaz ile birebir danışmanlık](https://dub.sh/okmentor) isteğe bağlıdır.

- [HeyGen](https://heygen.com/?sid=rewardful&via=akin) — bu linkten kayıt olursan komisyon alabilirim.
- [Manychat](https://manychat.partnerlinks.io/brlpz7g4j2eo-ogcg6e) — bu linkten kayıt olursan komisyon alabilirim.

[Gizlilik](GIZLILIK.md) · [Benzer projeler](benzerler.md) · [MIT lisansı](LICENSE)
