-- BeBu | Uygulamanın kullandığı dört sorgu fonksiyonu.
BEGIN;

CREATE FUNCTION public.favori_tarifleri_getir(p_kullanici_id integer) RETURNS TABLE(tarif_id integer, tarif_adi text, kategori_adi text, mutfak_adi text, gorsel_url text)
    LANGUAGE sql STABLE
    AS $$
    SELECT
        t.tarif_id,
        t.tarif_adi,
        k.kategori_adi,
        m.ad,
        t.gorsel_url
    FROM public.favori_tarif f
    JOIN public.tarif t
        ON f.tarif_id = t.tarif_id
    JOIN public.tarif_kategorisi k
        ON t.kategori_id = k.kategori_id
    LEFT JOIN public.mutfak m
        ON t.mutfak_id = m.mutfak_id
    WHERE f.kullanici_id = p_kullanici_id
    ORDER BY t.tarif_adi;
$$;

CREATE FUNCTION public.gunun_menusu(p_tarih date) RETURNS TABLE(ogun_id integer, ogun_adi text, tarif_id integer, tarif_adi text, gorsel_url text)
    LANGUAGE sql STABLE
    AS $$
    SELECT
        o.ogun_id,
        o.ad::TEXT,
        t.tarif_id,
        t.tarif_adi,
        t.gorsel_url
    FROM public.gunluk_menu gm
    CROSS JOIN public.ogun o
    LEFT JOIN public.menu_detay md
        ON gm.menu_id = md.menu_id
        AND o.ogun_id = md.ogun_id
    LEFT JOIN public.tarif t
        ON md.tarif_id = t.tarif_id
    WHERE gm.tarih = p_tarih
    ORDER BY o.ogun_id;
$$;

CREATE FUNCTION public.kategoriye_gore_tarifler(p_kategori_id integer) RETURNS TABLE(tarif_id integer, tarif_adi text, kategori_adi text, mutfak_adi text, yapilis text, gorsel_url text)
    LANGUAGE sql STABLE
    AS $$
    SELECT
        t.tarif_id,
        t.tarif_adi,
        k.kategori_adi,
        m.ad,
        t.yapilis,
        t.gorsel_url
    FROM public.tarif t
    JOIN public.tarif_kategorisi k
        ON t.kategori_id = k.kategori_id
    LEFT JOIN public.mutfak m
        ON t.mutfak_id = m.mutfak_id
    WHERE t.kategori_id = p_kategori_id
    ORDER BY t.tarif_adi;
$$;

CREATE FUNCTION public.spora_gore_egzersizler(p_spor_id integer) RETURNS TABLE(egzersiz_id integer, egzersiz_adi text, spor_adi text, aciklama text)
    LANGUAGE sql STABLE
    AS $$
    SELECT
        e.egzersiz_id,
        e.ad::TEXT,
        s.ad::TEXT,
        e.aciklama
    FROM public.egzersiz e
    JOIN public.spor_turu s
        ON e.spor_id = s.spor_id
    WHERE s.spor_id = p_spor_id
       OR s.ust_spor_id = p_spor_id
    ORDER BY e.ad;
$$;

COMMIT;
