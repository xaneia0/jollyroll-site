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

## Sıradaki konular (yukarıdan aşağı)
1. dogum-gunu-oyunlari — Doğum günü partisi oyunları (yetişkin/arkadaş)
2. iki-dogru-bir-yalan — İki doğru bir yalan örnekleri
3. arkadaslara-sorulacak-sorular — Arkadaşa sorulacak sorular
4. sevgiliyle-oynanacak-oyunlar — Sevgiliyle evde oynanacak oyunlar (Sevgililer Günü sayfasından önce yayınlanırsa ona iç link verir)
5. sevgililer-gunu-oyunlari — 14 Şubat için (Ocak sonunda yayınla, ~25 Oca 2027 haftası)
6. telefonla-oynanan-parti-oyunlari — Telefonla oynanan grup oyunları
7. komik-ceza-fikirleri — Oyunlar için komik ceza fikirleri
8. tanisma-oyunlari — Buz kırıcı / tanışma oyunları
9. bayram-aile-oyunlari — Bayramda aileyle oyunlar (Ramazan Bayramı ~20 Mart 2027; Şubat sonu yayınla)
10. kamp-ve-tatil-oyunlari — Kampta ve tatilde oynanacak oyunlar (bahara doğru öne al, Nisan–Mayıs)
11. doğruluk soruları sadece (dogruluk-sorulari) / cesaret görevleri sadece (cesaret-gorevleri)
12. kim-daha-cok-sorulari-sevgili — Çiftler için kim daha çok
13. (yeni fikir) pijama-partisi-oyunlari — kız kıza sayfasından ayrı, pijama partisi niyetine odaklı
14. (yeni fikir) zor-hangisini-tercih-edersin / sevgiliye-hangisini-tercih-edersin — tercih sayfası tutarsa alt niyet sayfaları
15. (yeni fikir) yilbasi-oyunlari sayfasını 2027 için güncelle (Aralık 2027 başı)

## Günlük
- 14 Ara 2026: Site kuruldu, 6 sayfa + gizlilik, Search Console doğrulandı, sitemap gönderildi, GA4 + Meta Pikseli (3643245272517743) çerez onaylı eklendi.
- 15 Ara 2026: 3 sayfa eklendi (kız kıza oyunlar, sevgiliye 100 soru, hangisini tercih edersin 100 soru). build.py: sayfa başına "date" (yayın tarihi, sitemap lastmod) ve "related" (ilgili kartlar) alanları eklendi; eski sayfalar etkilenmedi. Kamp/tatil konusu mevsimi gelince yapılmak üzere aşağı alındı.
