# jollyroll.online SEO planı

**Hedef:** Haziran 2027'ye kadar ayda 1000 organik (Google) ziyaretçi.
Ara hedefler: Şubat 2027 sonu ~200/ay, Nisan 2027 sonu ~500/ay, Haziran 2027 ~1000/ay.
Ölçüm: Google Search Console (sc-domain:jollyroll.online) "Performans > Toplam tıklama" ve GA4 mülkü "jollyroll.online" (Google etiketi GTM-MDN95P9H).

## Kurallar
- Site yeni ve Google sayfaların çoğunu henüz dizine almadı (28 Ara: 2/14). Bu dönemde haftada **1 yeni sayfa** yeter; kalan emek mevcut sayfaları güçlendirmeye (yeni bölüm, yan kelime) gider. Dizinlenen sayfa sayısı 10'u geçince tekrar haftada 2–3'e çık.
- Her sayfa tek bir arama niyetine odaklanır (başlık = aranan ifade). Aynı ana kelimeyi iki sayfa hedeflemez (aşağıdaki haritaya bak; örn. "sevgiliye sorulacak sorular" yalnız sevgiliye sayfasında, çiftler sayfası "çiftlere/evli çiftlere" hedefler).
- Başlık en fazla ~60 karakter, ana kelime başta; açıklama en fazla ~155 karakter. Yıl gerekiyorsa `{YEAR}` yaz (build otomatik doldurur, 15 Aralık'tan sonra gelecek yıl).
- Mevcut bir sayfanın içeriği değişince sayfaya `"updated": "YYYY-AA-GG"` ekle/güncelle (sitemap lastmod ve "Güncellendi" bundan gelir; "date" yayın tarihi olarak kalır).
- Görseller: `assets/` altına .jpg + aynı adla .webp koy (build WebP'yi kullanır). Fontlar kendi sunucumuzda (assets/fonts), Google Fonts yok.
- İçerik özgün, Türkçe, doğal. Liste sayısı başlıkta yazanla birebir aynı olmalı (build.py sayıları yazdırır).
- Uygunsuz/açık içerik yok; çift soruları romantik ve hafif. Uygulamada olmayan şeyleri “uygulamadaki kartlar” diye sunma.
- Her sayfada 3 uygulama CTA'sı (ctas), 3–4 SSS, ilgili sayfalara iç link.
- Yeni sayfa content.py'deki PAGES listesinin SONUNA eklenir; `python3 _src/build.py` ile üretilir (repo kökünden).

## Yayında olan sayfalar
- /dogruluk-mu-cesaret-mi-sorulari/ (14 Ara 2026)
- /ben-hic-sorulari/ (14 Ara 2026)
- /kim-daha-cok-sorulari/ (14 Ara 2026)
- /ciftlere-sorulacak-sorular/ (14 Ara 2026)
- /evde-arkadaslarla-oynanacak-oyunlar/ (14 Ara 2026)
- /yilbasi-oyunlari/ (14 Ara 2026)
- /kiz-kiza-oynanacak-oyunlar/ (15 Ara 2026) — 15 oyun + 40 sohbet sorusu
- /sevgiliye-sorulacak-sorular/ (15 Ara 2026) — 100 soru
- /hangisini-tercih-edersin-sorulari/ (15 Ara 2026) — 100 soru
- /dogum-gunu-oyunlari/ (22 Ara 2026) — 20 oyun + 40 soru
- /iki-dogru-bir-yalan/ (22 Ara 2026) — kurallar + 100 örnek cümle
- /arkadaslara-sorulacak-sorular/ (22 Ara 2026) — 100 soru
- /sise-cevirmece-sorulari/ (29 Ara 2026) — kurallar, 5 oynanış, 60 soru + 20 görev (80 madde)

## Anahtar kelime haritası (Google öneri verisi, 28 Ara 2026)
| Sayfa | Ana kelime | Yan kelimeler (başlık/H2/SSS'de geçmeli) |
|---|---|---|
| dogruluk-mu-cesaret-mi-sorulari | doğruluk mu cesaret mi soruları | dc soruları, zor doğruluk soruları, sevgiliye doğruluk soruları, cesaret görevleri, sevgiliye cesaret görevleri, şişe çevirmece |
| ben-hic-sorulari | ben hiç soruları | ben hiç yapmadım soruları, zor, komik, sevgili, arkadaş |
| kim-daha-cok-sorulari | kim daha çok soruları | en çok kim soruları, kim daha çok oyunu, sevgili (kim daha çok seviyor) |
| ciftlere-sorulacak-sorular | çiftlere sorulacak sorular | evli çiftlere sorulacak sorular, çiftlere sorulacak sorular oyun, eğlenceli, zor |
| sevgiliye-sorulacak-sorular | sevgiliye sorulacak sorular | romantik, komik, zor, tanımak için, mesajla, test |
| arkadaslara-sorulacak-sorular | arkadaşa sorulacak sorular | zor, komik, beni ne kadar tanıyorsun, test, kısa |
| evde-arkadaslarla-oynanacak-oyunlar | evde arkadaşlarla oynanacak oyunlar | evde oynanacak oyunlar 2/3/4 kişilik, malzemesiz, grup oyunları evde, yetişkin |
| hangisini-tercih-edersin-sorulari | hangisini tercih edersin soruları | zor, komik, sevgili, oyunu |
| iki-dogru-bir-yalan | iki doğru bir yalan oyunu | nasıl oynanır, örnekler |
| sise-cevirmece-sorulari | şişe çevirmece soruları | şişe çevirmece oyunu, nasıl oynanır, görevleri, komik |
| dogum-gunu-oyunlari | doğum günü oyunları | yetişkin, evde, parti oyunları |
| kiz-kiza-oynanacak-oyunlar | kız kıza oynanacak oyunlar | evde kız kıza, pijama partisi |
| ana sayfa | jolly roll / telefonla oynanan grup oyunları | arkadaş oyunları, tek telefon |

## Sıradaki konular (yukarıdan aşağı)
0. (veriyle öne alındı) komik-ceza-fikirleri — "ceza fikirleri, komik ceza fikirleri, ceza fikirleri oyun"; tüm oyun sayfalarına iç link
1. sevgiliyle-oynanacak-oyunlar — Sevgiliyle oynanacak oyunlar (öneriler: "yüz yüze", "soru cevap", "sözlü", "telefondan") (Sevgililer Günü sayfasından önce yayınlanırsa ona iç link verir)
2. telefonla-oynanan-parti-oyunlari — Telefonla oynanan grup oyunları
4. sevgililer-gunu-oyunlari — 14 Şubat için (Ocak sonunda yayınla, ~25 Oca 2027 haftası)
5. tanisma-oyunlari — Buz kırıcı / tanışma oyunları (iki doğru bir yalan sayfasına iç link)
6. bayram-aile-oyunlari — Bayramda aileyle oyunlar (Ramazan Bayramı ~20 Mart 2027; Şubat sonu yayınla)
7. kamp-ve-tatil-oyunlari — Kampta ve tatilde oynanacak oyunlar (bahara doğru öne al, Nisan–Mayıs)
8. doğruluk soruları sadece (dogruluk-sorulari) / cesaret görevleri sadece (cesaret-gorevleri) — DC sayfası dizine girip sıralama alana kadar BEKLE (yamyamlık riski)
10. (yeni fikir) pijama-partisi-oyunlari — kız kıza sayfasından ayrı, pijama partisi niyetine odaklı
11. (yeni fikir) zor-hangisini-tercih-edersin / sevgiliye-hangisini-tercih-edersin — tercih sayfası tutarsa alt niyet sayfaları
12. (yeni fikir) yilbasi-oyunlari sayfasını 2027 için güncelle (Aralık 2027 başı)
13. (yeni fikir) beni-ne-kadar-taniyorsun-sorulari — arkadaş/sevgili testi (arkadaşa sorulacak sorular sayfasındaki 10 soruluk testten büyütülür)
14. (yeni fikir) dogum-gunu-mesajlari değil; sevgiliye-dogum-gunu-surprizi-oyunlari — doğum günü sayfası tutarsa alt niyet

## Günlük
- 14 Ara 2026: Site kuruldu, 6 sayfa + gizlilik, Search Console doğrulandı, sitemap gönderildi, GA4 + Meta Pikseli (3643245272517743) çerez onaylı eklendi.
- 15 Ara 2026: 3 sayfa eklendi (kız kıza oyunlar, sevgiliye 100 soru, hangisini tercih edersin 100 soru). build.py: sayfa başına "date" (yayın tarihi, sitemap lastmod) ve "related" (ilgili kartlar) alanları eklendi; eski sayfalar etkilenmedi. Kamp/tatil konusu mevsimi gelince yapılmak üzere aşağı alındı.
- 22 Ara 2026: 3 sayfa eklendi (doğum günü oyunları 20 oyun + 40 soru, iki doğru bir yalan 100 örnek, arkadaşa sorulacak 100 soru). Sevgililer Günü sayfası Ocak sonuna bırakıldı.
- 26–28 Ara 2026: Çok dilli yapı. TR kökte kalır; en, es, pt, de, pl, cs, ko, ar `/<kod>/` altında (her dilde ana sayfa + 6 içerik sayfası, yerel arama ifadeleriyle yeniden yazıldı, birebir çeviri değil). İçerik `_src/i18n/<kod>.py`, ortak "key" ile hreflang (x-default = en). Arapça RTL; yılbaşı yerine Ramazan sayfası (key "ramadan"). Dile özel görseller `_src/img/make_imgs.py` + `texts.py` → `assets/<kod>/` (og dahil). Sitemap 70 URL, Search Console'a yeniden gönderildi.
  Not: ar, de, pt uygulama içi dil değil; sayfalar bunu açıkça söylüyor. Haftalık görev şimdilik yalnız TR sayfa ekler; yabancı dillere sayfa eklenecekse aynı key yapısıyla eklenmeli.
  Trafik (28 Ara): GA4 son 28 gün 1 oturum (çerez onayı varsayılan reddedildiği için GA neredeyse hiç saymıyor), Search Console 13–26 Ara: 16 gösterim, 2 tıklama; dizinde 2 sayfa, 12 sayfa "keşfedildi, dizine eklenmedi".
- 28 Ara 2026: Teknik + kelime çalışması. Google öneri verisiyle kelime haritası çıkarıldı (yukarıda). 7 sayfaya yeni bölüm eklendi: DC (zor doğruluk soruları 20, sevgiliye cesaret görevleri 10 → 130), Ben Hiç (zor 15 → 115), Kim Daha Çok (sevgililer 15 → 95), Çiftler (evli çiftler 15 → 95), Sevgiliye (zor 15 → 115), Arkadaşa (zor 15 → 115), Evde oyunlar (2/3/4/5+ kişilik rehberi). Başlıklar ≤60, açıklamalar ≤155 karaktere çekildi; çiftler sayfasından "sevgiliye sorulacak" çıkarıldı (yamyamlık). Ana sayfa başlığı "Arkadaş Oyunları – Tek Telefonla Oynanan Grup Oyunu". Google Fonts kaldırıldı (fontlar kendi sunucumuzda, preload), görseller WebP (%55 küçük), hero görseline fetchpriority, {YEAR} ve "updated" alanı eklendi.
- 28 Ara 2026: Search Console'da 9 sayfa için dizine ekleme istendi (DC, sevgiliye, ben hiç, arkadaşa, evde oyunlar, çiftler, kim daha çok, hangisini, iki doğru). Durum: yalnız DC sayfası dizindeydi; diğerleri "Google'da yok" (bir kısmı "URL bilinmiyor"). Sırada (günlük kota ~10): kız kıza, doğum günü, yılbaşı, ardından /en/ ve diğer dillerin ana sayfaları.
- 29 Ara 2026: 1 sayfa eklendi (şişe çevirmece: kurallar, 5 oynanış, 80 soru/görev; ct seo_sise). Haftalık görev 2–3 sayfa diyor ama buradaki kurala (dizin <10 iken haftada 1) uyuldu. DC sayfasının "nasıl oynanır" bölümüne şişe çevirmece iç linki eklendi (updated 29 Ara). Sıradaki: komik-ceza-fikirleri (şişe çevirmece sayfasının ipuçları bölümünden de link verilmeli).
