-- BeBu | Örnek başlangıç verileri. Neon kayıtlarının yedeği değildir.
BEGIN;

INSERT INTO public.ogun (ad)
VALUES ('Kahvaltı'), ('Öğle Yemeği'), ('Ara Öğün'), ('Akşam Yemeği')
ON CONFLICT (ad) DO NOTHING;

INSERT INTO public.tarif_kategorisi (kategori_adi)
VALUES ('Kahvaltı')
ON CONFLICT (kategori_adi) DO NOTHING;

COMMIT;
