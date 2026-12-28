# jollyroll.online SEO planı

**Hedef:** Haziran 2027'ye kadar ayda 1000 organik (Google) ziyaretçi.
Ara hedefler: Şubat 2027 sonu ~200/ay, Nisan 2027 sonu ~500/ay, Haziran 2027 ~1000/ay.
Ölçüm: Google Search Console (sc-domain:jollyroll.online) "Performans > Toplam tıklama" ve GA4 mülkü "jollyroll.online" (Google etiketi GTM-MDN95P9H).

## Kurallar
- Her hafta 2–3 yeni sayfa. Her sayfa tek bir arama niyetine odaklanır (başlık = aranan ifade).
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

## Sıradaki konular (yukarıdan aşağı)
1. sevgiliyle-oynanacak-oyunlar — Sevgiliyle evde oynanacak oyunlar (Sevgililer Günü sayfasından önce yayınlanırsa ona iç link verir)
2. telefonla-oynanan-parti-oyunlari — Telefonla oynanan grup oyunları
3. komik-ceza-fikirleri — Oyunlar için komik ceza fikirleri
4. sevgililer-gunu-oyunlari — 14 Şubat için (Ocak sonunda yayınla, ~25 Oca 2027 haftası)
5. tanisma-oyunlari — Buz kırıcı / tanışma oyunları (iki doğru bir yalan sayfasına iç link)
6. bayram-aile-oyunlari — Bayramda aileyle oyunlar (Ramazan Bayramı ~20 Mart 2027; Şubat sonu yayınla)
7. kamp-ve-tatil-oyunlari — Kampta ve tatilde oynanacak oyunlar (bahara doğru öne al, Nisan–Mayıs)
8. doğruluk soruları sadece (dogruluk-sorulari) / cesaret görevleri sadece (cesaret-gorevleri)
9. kim-daha-cok-sorulari-sevgili — Çiftler için kim daha çok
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
