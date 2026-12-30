# LUX TECHNOLOGIES — Hoş Geldin Botu

Sunucuya katılan üyeye örnekteki gibi mor tonlu Embed mesajı gönderir: sunucu adı, üye etiketi, sunucuya katılım sırası ve üye avatarı. Emoji ID alanları hazır; ID'ler geldiğinde `.env` dosyasına eklenebilir.

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

`.env` içindeki `DISCORD_TOKEN` alanına bot tokenini girin. Tokeni Git'e göndermeyin.

## Discord ayarları

Developer Portal'da bot için **Server Members Intent** açılmalıdır. Botu `bot` ve `applications.commands` kapsamlarıyla sunucuya ekleyin; karşılama kanalında mesaj gönderme ve Embed bağlantıları ekleme izinlerini verin.

## Çalıştırma

```bash
python main.py
```

İlk komutların hemen görünmesi için `.env` içine `TEST_GUILD_ID` ekleyin. Boş bırakılırsa komutlar global olarak senkronize edilir ve Discord'da görünmeleri biraz zaman alabilir.

## Komutlar

- `/hosgeldin kanal`: gönderim kanalını ayarlar.
- `/hosgeldin mesaj`: Embed açıklamasını düzenler.
- `/hosgeldin deneme`: önizleme gönderir.
- `/hosgeldin durum`: ayar durumunu gösterir.

Mesaj yer tutucuları: `{guild.name}`, `{guild.count}`, `{user.mention}`, `{channel}`, `{welcome_emoji}`, `{staff_emoji}`, `{customize_emoji}`.

Emoji eşleşmeleri:

- Yıldız emoji (`starbld`, ID: `1587788605844361299`) → `WELCOME_EMOJI_ID`
- Çizgi emoji (`linebld`, ID: `158778769116855347`) → `STAFF_EMOJI_ID`
- Görünmez emoji (`invsbld`, ID: `1587787788864979085`) → `CUSTOMIZE_EMOJI_ID`

ID'ler `.env.example` dosyasına hazır eklenmiştir. Emoji botun sunucuda erişebildiği emojilerden değilse standart emoji kullanılır.
