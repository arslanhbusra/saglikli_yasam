-- BeBu | Önce tetikleyici fonksiyonları, ardından dört tetikleyici oluşturulur.
BEGIN;

CREATE FUNCTION public.spor_dongusu_kontrol() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN

    IF NEW.ust_spor_id IS NOT NULL THEN

        IF EXISTS (
            WITH RECURSIVE ust_sporlar AS (
                SELECT spor_id, ust_spor_id
                FROM public.spor_turu
                WHERE spor_id = NEW.ust_spor_id

                UNION

                SELECT s.spor_id, s.ust_spor_id
                FROM public.spor_turu s
                JOIN ust_sporlar u
                    ON s.spor_id = u.ust_spor_id
            )
            SELECT 1
            FROM ust_sporlar
            WHERE spor_id = NEW.spor_id
        ) THEN

            RAISE EXCEPTION
            'Spor türleri arasında döngüsel ilişki oluşturulamaz.';

        END IF;

    END IF;

    RETURN NEW;

END;
$$;

CREATE FUNCTION public.uye_turu_kontrol() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN

    IF NOT EXISTS (
        SELECT 1
        FROM public.kullanici
        WHERE kullanici_id = NEW.kullanici_id
          AND kullanici_turu = 'uye'
    ) THEN

        RAISE EXCEPTION
        'Yalnızca üye türündeki kullanıcılar üye tablosuna eklenebilir.';

    END IF;

    RETURN NEW;

END;
$$;

CREATE FUNCTION public.yeni_uye_kaydi_olustur() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    INSERT INTO public.uye (kullanici_id)
    VALUES (NEW.kullanici_id);

    RETURN NEW;
END;
$$;

CREATE FUNCTION public.yorum_icerigini_kontrol_et() RETURNS trigger
    LANGUAGE plpgsql
    AS $_$
BEGIN
    IF NEW.icerik IS NULL OR NEW.icerik ~ '^[[:space:]]*$' THEN
        RAISE EXCEPTION 'Yorum içeriği boş olamaz.';
    END IF;

    RETURN NEW;
END;
$_$;

CREATE TRIGGER trg_bos_yorumu_engelle
BEFORE INSERT OR UPDATE OF icerik ON public.yorum
FOR EACH ROW EXECUTE FUNCTION public.yorum_icerigini_kontrol_et();

CREATE TRIGGER trg_spor_dongusu_engelle
AFTER INSERT OR UPDATE OF ust_spor_id ON public.spor_turu
FOR EACH ROW EXECUTE FUNCTION public.spor_dongusu_kontrol();

CREATE TRIGGER trg_uye_turu_kontrol
BEFORE INSERT OR UPDATE OF kullanici_id ON public.uye
FOR EACH ROW EXECUTE FUNCTION public.uye_turu_kontrol();

CREATE TRIGGER trg_yeni_uye_kaydi
AFTER INSERT ON public.kullanici
FOR EACH ROW WHEN ((new.kullanici_turu = 'uye'::text))
EXECUTE FUNCTION public.yeni_uye_kaydi_olustur();

COMMIT;
