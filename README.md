# Discord Sohbet Botu 🤖

Python ve discord.py kullanılarak geliştirilmiş, eğlenceli ve kullanışlı
komutlara sahip bir Discord sohbet botu.

## ✨ Özellikler

-   Kullanıcılarla selamlaşır ve sohbet eder.
-   Rastgele veya belirli meme görselleri gönderir.
-   Rastgele ördek görseli paylaşır.
-   Film önerileri sunar.
-   Geri dönüşüm ve el işi fikirleri verir.
-   Kullanılabilir komutları listeler.

## 📋 Komutlar

  Komut                       Açıklama
  --------------------------- ----------------------------------------------------
  `$merhaba`                  Bot kendini tanıtır.
  `$heh [sayı]`               İstenen sayıda `he` yazar. Varsayılan değer 5'tir.
  `$yardim`                   Komut listesini gösterir.
  `$naber`                    Kullanıcının nasıl olduğunu sorar.
  `$iyiyim`                   Sohbet yanıtı verir.
  `$canim_sikildi`            Oyun sitesi önerileri gönderir.
  `$bana_film_onerir_misin`   Film önerileri gönderir.
  `$mem`                      `images` klasöründen rastgele görsel gönderir.
  `$mem1` -- `$mem7`          Belirli meme görsellerini gönderir.
  `$duck`                     Rastgele ördek görseli gönderir.
  `$fikir`                    Rastgele geri dönüşüm/el işi fikri verir.

## 🛠️ Gereksinimler

-   Python 3.10 veya üzeri
-   Discord hesabı ve Discord Developer Portal üzerinden oluşturulmuş
    bir bot
-   İnternet bağlantısı

## 📦 Kurulum

1.  Projeyi bilgisayarına indir veya klonla.
2.  Terminali proje klasöründe aç.
3.  Gerekli kütüphaneleri yükle:

``` bash
pip install discord.py requests
```

## 📁 Klasör yapısı

Proje dosyalarının aşağıdaki gibi düzenlenmesi gerekir:

``` text
discord-bot/
├── bot.py
├── README.md
└── images/
    ├── mem1.png
    ├── mem2.png
    ├── mem3.png
    ├── mem4.png
    ├── mem5.png
    ├── mem6.png
    └── mem7.png
```

`images` klasörüne kendi meme görsellerini ekleyebilirsin. `$mem` komutu
bu klasördeki dosyalardan rastgele birini seçer.

## 🔐 Bot token'ını ayarlama

Bot token'ını kimseyle paylaşma ve kaynak koduna doğrudan yazma.

Önce token'ını bir ortam değişkeni olarak ayarla.

Windows PowerShell:

``` powershell
$env:DISCORD_TOKEN="BURAYA_YENI_TOKEN"
```

Linux / macOS:

``` bash
export DISCORD_TOKEN="BURAYA_YENI_TOKEN"
```

Ardından `bot.py` dosyasının sonundaki çalıştırma satırını şu şekilde
düzenle:

``` python
bot.run(os.getenv("DISCORD_TOKEN"))
```

> Token'ını daha önce herkese açık bir yerde paylaştıysan Discord
> Developer Portal üzerinden yenile.

## ▶️ Botu çalıştırma

Terminalde şu komutu çalıştır:

``` bash
python bot.py
```

Bot başarıyla giriş yaptığında terminalde giriş mesajını görürsün.

## ⚙️ Discord ayarları

Discord Developer Portal üzerinden botunun **Message Content Intent**
ayarını etkinleştirmen gerekir. Kodda da
`intents.message_content = True` ayarı bulunmaktadır.

Botu sunucuna eklerken mesajları görüntüleme ve mesaj gönderme
izinlerini vermelisin.

## 📝 Notlar

-   `$mem` komutunun çalışması için `images` klasörünün bulunması ve
    içinde görseller olması gerekir.
-   `$mem1` ile `$mem7` komutları ilgili PNG dosyalarını arar.
-   `$duck` komutu ördek görseli sağlayan Random Duck API hizmetini
    kullanır.
-   İnternet bağlantısı gereklidir.

## 📄 Lisans

Bu proje eğitim ve kişisel kullanım amacıyla hazırlanmıştır.
