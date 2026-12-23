# Instagram yorumundan randevu bağlantısına

Hedef, seçtiğin Reels videosuna **RANDEVU** yazan kişiye önce kısa bir soru göstermek. Kişi düğmeye dokunursa randevu sayfanı alır. Sipariş için kelimeyi ve sayfayı birlikte değiştir. Program bu ayarları Manychat’e aktarmıyor.

## Hesabı bağla

1. Instagram hesabın profesyonel olmalı. İşletme veya içerik üreticisi hesabı kullan.
2. Manychat’te sol menüden **Settings → Instagram → Connect** seç. Hesap zaten bağlıysa bu kısmı atla.
3. **Connect Via Instagram** seç. Açılan pencerede işletmenin hesabını ve izinleri kontrol et. Uygunsa **Allow**, ardından **Let’s start** seç. Bazı özellikler bu bağlantı yönteminde sınırlı olabilir.

[Resmî resimli bağlantı rehberi](https://help.manychat.com/en/articles/17741886-how-to-connect-instagram-to-manychat)

## Yorumu ve mesajı eşleştir

1. **Automations → My Automations → + New Automation** yolunu izle. **Auto-DM links from comments** kartını seç.
2. **A specific post or reel** seç. Sadece teklifin geçtiği videoya tıkla.
3. Belirli kelime içeren yorumları seç. `isletme.json` içindeki `yorum_kelimesi` değerini aynen gir. Örnekte **RANDEVU**. Her yoruma cevap seçeneğini ve herkese açık yanıtı kapalı tut.
4. **Opening DM** seçeneğini aç. “Merhaba! Randevu sayfasını göndereyim mi?” yaz. Düğmeye “Evet, gönder” yaz. Bu ilk düğme sohbeti başlatır.
5. Takip istemeyi ve e-posta toplamayı kapalı bırak. Bağlantılı mesaj bölümüne “Uygun saatlere buradan bakabilirsin.” yaz. Bağlantı ekleme düğmesine tıkla. Başlığa “Saatleri gör” yaz. Adres alanına kendi randevu sayfanın tam HTTPS adresini yapıştır.
6. Tıklamayana tekrar mesaj gönderme seçeneğini kapat. Telefon önizlemesinde metinleri oku. Bağlantıyı ayrı bir pencerede açıp doğru işletmeyi gösterdiğini kontrol et.
7. Taslak aşamasında burada dur. Sağ üstteki **Go Live** akışı etkinleştirir. Yalnızca hazır olduğunda bu düğmeye bas. Etkinleştirdikten sonra izinli bir deneme hesabıyla seçili videoda kelimeyi dene. İlk mesajdaki düğmeye dokununca doğru sayfa gelmeli.

Mesaj gelmezse doğru hesabı, seçili videoyu, kelimeyi ve çakışan diğer otomasyonları kontrol et. Soğuk mesaj veya toplu DM gönderme.

[Resmî yorumdan mesaja rehberi](https://help.manychat.com/en/articles/17742037-quick-automation-auto-dm-links-from-comments) · [Instagram sorun giderme](https://help.manychat.com/en/articles/17741923-instagram-automation-troubleshooting)
