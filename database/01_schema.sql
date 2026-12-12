-- BeBu | Boş bir PostgreSQL veritabanında ilk olarak bu dosyayı çalıştırın.
BEGIN;

CREATE SCHEMA IF NOT EXISTS public;

CREATE TABLE public.beslenme_turu (
    beslenme_id integer NOT NULL,
    ad text NOT NULL,
    aciklama text
);

ALTER TABLE public.beslenme_turu ALTER COLUMN beslenme_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.beslenme_turu_beslenme_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.blog (
    blog_id integer NOT NULL,
    yazar_id integer NOT NULL,
    baslik character varying NOT NULL,
    icerik text NOT NULL,
    tarih timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);

ALTER TABLE public.blog ALTER COLUMN blog_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.blog_blog_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.egzersiz (
    egzersiz_id integer NOT NULL,
    spor_id integer NOT NULL,
    ad character varying NOT NULL,
    aciklama text
);

ALTER TABLE public.egzersiz ALTER COLUMN egzersiz_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.egzersiz_egzersiz_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.egzersiz_ekipman (
    egzersiz_id integer NOT NULL,
    ekipman_id integer NOT NULL
);

CREATE TABLE public.egzersiz_kas (
    egzersiz_id integer NOT NULL,
    kas_id integer NOT NULL
);

CREATE TABLE public.egzersiz_kaynak (
    id integer NOT NULL,
    egzersiz_id integer NOT NULL,
    kaynak character varying(100) NOT NULL,
    kaynak_id character varying(100) NOT NULL,
    kaynak_url text,
    lisans text,
    yazar text,
    yazar_gecmisi text,
    ekipman_durumu character varying(50)
);

ALTER TABLE public.egzersiz_kaynak ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.egzersiz_kaynak_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.ekipman (
    ekipman_id integer NOT NULL,
    ad character varying NOT NULL
);

ALTER TABLE public.ekipman ALTER COLUMN ekipman_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.ekipman_ekipman_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.favori_tarif (
    kullanici_id integer NOT NULL,
    tarif_id integer NOT NULL
);

CREATE TABLE public.gunluk_menu (
    menu_id integer NOT NULL,
    tarih date NOT NULL,
    olusturan_id integer NOT NULL
);

ALTER TABLE public.gunluk_menu ALTER COLUMN menu_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.gunluk_menu_menu_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.kas_grubu (
    kas_id integer NOT NULL,
    ad character varying NOT NULL
);

ALTER TABLE public.kas_grubu ALTER COLUMN kas_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.kas_grubu_kas_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.kullanici (
    kullanici_id integer NOT NULL,
    ad text NOT NULL,
    soyad text NOT NULL,
    email text NOT NULL,
    sifre_hash text NOT NULL,
    kullanici_turu text NOT NULL,
    CONSTRAINT kullanici_kullanici_turu_check CHECK ((kullanici_turu = ANY (ARRAY['uye'::text, 'yonetici'::text])))
);

ALTER TABLE public.kullanici ALTER COLUMN kullanici_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.kullanici_kullanici_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.malzeme (
    malzeme_id integer NOT NULL,
    ad text NOT NULL
);

ALTER TABLE public.malzeme ALTER COLUMN malzeme_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.malzeme_malzeme_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.malzeme_protein (
    malzeme_id integer NOT NULL,
    protein_id integer NOT NULL
);

CREATE TABLE public.menu_detay (
    detay_id integer NOT NULL,
    menu_id integer NOT NULL,
    ogun_id integer NOT NULL,
    tarif_id integer NOT NULL
);

ALTER TABLE public.menu_detay ALTER COLUMN detay_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.menu_detay_detay_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.mutfak (
    mutfak_id integer NOT NULL,
    ad text NOT NULL
);

ALTER TABLE public.mutfak ALTER COLUMN mutfak_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.mutfak_mutfak_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.ogun (
    ogun_id integer NOT NULL,
    ad character varying NOT NULL
);

ALTER TABLE public.ogun ALTER COLUMN ogun_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.ogun_ogun_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.protein_turu (
    protein_id integer NOT NULL,
    ad text NOT NULL
);

ALTER TABLE public.protein_turu ALTER COLUMN protein_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.protein_turu_protein_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.spor_turu (
    spor_id integer NOT NULL,
    ad character varying NOT NULL,
    ust_spor_id integer,
    CONSTRAINT spor_turu_kendi_ustu_olamaz CHECK (((ust_spor_id IS NULL) OR (ust_spor_id <> spor_id)))
);

ALTER TABLE public.spor_turu ALTER COLUMN spor_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.spor_turu_spor_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.tarif (
    tarif_id integer NOT NULL,
    tarif_adi text NOT NULL,
    yapilis text NOT NULL,
    kategori_id integer NOT NULL,
    gorsel_url text,
    mutfak_id integer
);

CREATE TABLE public.tarif_beslenme (
    tarif_id integer NOT NULL,
    beslenme_id integer NOT NULL
);

CREATE TABLE public.tarif_kategorisi (
    kategori_id integer NOT NULL,
    kategori_adi text NOT NULL
);

ALTER TABLE public.tarif_kategorisi ALTER COLUMN kategori_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.tarif_kategorisi_kategori_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.tarif_kaynak (
    id integer NOT NULL,
    tarif_id integer NOT NULL,
    kaynak character varying(100) NOT NULL,
    kaynak_id character varying(100) NOT NULL,
    kaynak_url text,
    lisans text,
    yazar text
);

ALTER TABLE public.tarif_kaynak ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.tarif_kaynak_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.tarif_malzeme (
    tarif_id integer NOT NULL,
    malzeme_id integer NOT NULL,
    miktar numeric(10,2),
    birim text,
    CONSTRAINT tarif_malzeme_miktar_check CHECK ((miktar > (0)::numeric))
);

ALTER TABLE public.tarif ALTER COLUMN tarif_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.tarif_tarif_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

CREATE TABLE public.uye (
    kullanici_id integer NOT NULL,
    kayit_tarihi timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);

CREATE TABLE public.yonetici (
    kullanici_id integer NOT NULL,
    yetki_seviyesi smallint NOT NULL
);

CREATE TABLE public.yorum (
    yorum_id integer NOT NULL,
    blog_id integer NOT NULL,
    kullanici_id integer NOT NULL,
    icerik text NOT NULL
);

ALTER TABLE public.yorum ALTER COLUMN yorum_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.yorum_yorum_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

-- Birincil anahtarlar ve benzersizlik kısıtları
ALTER TABLE ONLY public.beslenme_turu
    ADD CONSTRAINT beslenme_turu_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.beslenme_turu
    ADD CONSTRAINT beslenme_turu_pkey PRIMARY KEY (beslenme_id);

ALTER TABLE ONLY public.blog
    ADD CONSTRAINT blog_pkey PRIMARY KEY (blog_id);

ALTER TABLE ONLY public.egzersiz_ekipman
    ADD CONSTRAINT egzersiz_ekipman_pkey PRIMARY KEY (egzersiz_id, ekipman_id);

ALTER TABLE ONLY public.egzersiz_kas
    ADD CONSTRAINT egzersiz_kas_pkey PRIMARY KEY (egzersiz_id, kas_id);

ALTER TABLE ONLY public.egzersiz_kaynak
    ADD CONSTRAINT egzersiz_kaynak_kaynak_kaynak_id_key UNIQUE (kaynak, kaynak_id);

ALTER TABLE ONLY public.egzersiz_kaynak
    ADD CONSTRAINT egzersiz_kaynak_pkey PRIMARY KEY (id);

ALTER TABLE ONLY public.egzersiz
    ADD CONSTRAINT egzersiz_pkey PRIMARY KEY (egzersiz_id);

ALTER TABLE ONLY public.ekipman
    ADD CONSTRAINT ekipman_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.ekipman
    ADD CONSTRAINT ekipman_pkey PRIMARY KEY (ekipman_id);

ALTER TABLE ONLY public.favori_tarif
    ADD CONSTRAINT favori_tarif_pkey PRIMARY KEY (kullanici_id, tarif_id);

ALTER TABLE ONLY public.gunluk_menu
    ADD CONSTRAINT gunluk_menu_pkey PRIMARY KEY (menu_id);

ALTER TABLE ONLY public.gunluk_menu
    ADD CONSTRAINT gunluk_menu_tarih_key UNIQUE (tarih);

ALTER TABLE ONLY public.kas_grubu
    ADD CONSTRAINT kas_grubu_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.kas_grubu
    ADD CONSTRAINT kas_grubu_pkey PRIMARY KEY (kas_id);

ALTER TABLE ONLY public.kullanici
    ADD CONSTRAINT kullanici_email_key UNIQUE (email);

ALTER TABLE ONLY public.kullanici
    ADD CONSTRAINT kullanici_pkey PRIMARY KEY (kullanici_id);

ALTER TABLE ONLY public.malzeme
    ADD CONSTRAINT malzeme_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.malzeme
    ADD CONSTRAINT malzeme_pkey PRIMARY KEY (malzeme_id);

ALTER TABLE ONLY public.malzeme_protein
    ADD CONSTRAINT malzeme_protein_pkey PRIMARY KEY (malzeme_id, protein_id);

ALTER TABLE ONLY public.menu_detay
    ADD CONSTRAINT menu_detay_menu_ogun_unique UNIQUE (menu_id, ogun_id);

ALTER TABLE ONLY public.menu_detay
    ADD CONSTRAINT menu_detay_pkey PRIMARY KEY (detay_id);

ALTER TABLE ONLY public.mutfak
    ADD CONSTRAINT mutfak_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.mutfak
    ADD CONSTRAINT mutfak_pkey PRIMARY KEY (mutfak_id);

ALTER TABLE ONLY public.ogun
    ADD CONSTRAINT ogun_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.ogun
    ADD CONSTRAINT ogun_pkey PRIMARY KEY (ogun_id);

ALTER TABLE ONLY public.protein_turu
    ADD CONSTRAINT protein_turu_ad_key UNIQUE (ad);

ALTER TABLE ONLY public.protein_turu
    ADD CONSTRAINT protein_turu_pkey PRIMARY KEY (protein_id);

ALTER TABLE ONLY public.spor_turu
    ADD CONSTRAINT spor_turu_pkey PRIMARY KEY (spor_id);

ALTER TABLE ONLY public.tarif_beslenme
    ADD CONSTRAINT tarif_beslenme_pkey PRIMARY KEY (tarif_id, beslenme_id);

ALTER TABLE ONLY public.tarif_kategorisi
    ADD CONSTRAINT tarif_kategorisi_kategori_adi_key UNIQUE (kategori_adi);

ALTER TABLE ONLY public.tarif_kategorisi
    ADD CONSTRAINT tarif_kategorisi_pkey PRIMARY KEY (kategori_id);

ALTER TABLE ONLY public.tarif_kaynak
    ADD CONSTRAINT tarif_kaynak_kaynak_kaynak_id_key UNIQUE (kaynak, kaynak_id);

ALTER TABLE ONLY public.tarif_kaynak
    ADD CONSTRAINT tarif_kaynak_pkey PRIMARY KEY (id);

ALTER TABLE ONLY public.tarif_malzeme
    ADD CONSTRAINT tarif_malzeme_pkey PRIMARY KEY (tarif_id, malzeme_id);

ALTER TABLE ONLY public.tarif
    ADD CONSTRAINT tarif_pkey PRIMARY KEY (tarif_id);

ALTER TABLE ONLY public.uye
    ADD CONSTRAINT uye_pkey PRIMARY KEY (kullanici_id);

ALTER TABLE ONLY public.yonetici
    ADD CONSTRAINT yonetici_pkey PRIMARY KEY (kullanici_id);

ALTER TABLE ONLY public.yorum
    ADD CONSTRAINT yorum_pkey PRIMARY KEY (yorum_id);

-- Tablolar arasındaki yabancı anahtarlar
ALTER TABLE ONLY public.blog
    ADD CONSTRAINT blog_yazar_id_fkey FOREIGN KEY (yazar_id) REFERENCES public.yonetici(kullanici_id);

ALTER TABLE ONLY public.egzersiz_ekipman
    ADD CONSTRAINT egzersiz_ekipman_egzersiz_id_fkey FOREIGN KEY (egzersiz_id) REFERENCES public.egzersiz(egzersiz_id);

ALTER TABLE ONLY public.egzersiz_ekipman
    ADD CONSTRAINT egzersiz_ekipman_ekipman_id_fkey FOREIGN KEY (ekipman_id) REFERENCES public.ekipman(ekipman_id);

ALTER TABLE ONLY public.egzersiz_kas
    ADD CONSTRAINT egzersiz_kas_egzersiz_id_fkey FOREIGN KEY (egzersiz_id) REFERENCES public.egzersiz(egzersiz_id);

ALTER TABLE ONLY public.egzersiz_kas
    ADD CONSTRAINT egzersiz_kas_kas_id_fkey FOREIGN KEY (kas_id) REFERENCES public.kas_grubu(kas_id);

ALTER TABLE ONLY public.egzersiz_kaynak
    ADD CONSTRAINT egzersiz_kaynak_egzersiz_id_fkey FOREIGN KEY (egzersiz_id) REFERENCES public.egzersiz(egzersiz_id) ON DELETE CASCADE;

ALTER TABLE ONLY public.egzersiz
    ADD CONSTRAINT egzersiz_spor_id_fkey FOREIGN KEY (spor_id) REFERENCES public.spor_turu(spor_id);

ALTER TABLE ONLY public.favori_tarif
    ADD CONSTRAINT favori_tarif_kullanici_id_fkey FOREIGN KEY (kullanici_id) REFERENCES public.uye(kullanici_id);

ALTER TABLE ONLY public.favori_tarif
    ADD CONSTRAINT favori_tarif_tarif_id_fkey FOREIGN KEY (tarif_id) REFERENCES public.tarif(tarif_id);

ALTER TABLE ONLY public.gunluk_menu
    ADD CONSTRAINT gunluk_menu_olusturan_id_fkey FOREIGN KEY (olusturan_id) REFERENCES public.yonetici(kullanici_id);

ALTER TABLE ONLY public.malzeme_protein
    ADD CONSTRAINT malzeme_protein_malzeme_id_fkey FOREIGN KEY (malzeme_id) REFERENCES public.malzeme(malzeme_id);

ALTER TABLE ONLY public.malzeme_protein
    ADD CONSTRAINT malzeme_protein_protein_id_fkey FOREIGN KEY (protein_id) REFERENCES public.protein_turu(protein_id);

ALTER TABLE ONLY public.menu_detay
    ADD CONSTRAINT menu_detay_menu_id_fkey FOREIGN KEY (menu_id) REFERENCES public.gunluk_menu(menu_id);

ALTER TABLE ONLY public.menu_detay
    ADD CONSTRAINT menu_detay_ogun_id_fkey FOREIGN KEY (ogun_id) REFERENCES public.ogun(ogun_id);

ALTER TABLE ONLY public.menu_detay
    ADD CONSTRAINT menu_detay_tarif_id_fkey FOREIGN KEY (tarif_id) REFERENCES public.tarif(tarif_id);

ALTER TABLE ONLY public.spor_turu
    ADD CONSTRAINT spor_turu_ust_spor_id_fkey FOREIGN KEY (ust_spor_id) REFERENCES public.spor_turu(spor_id);

ALTER TABLE ONLY public.tarif_beslenme
    ADD CONSTRAINT tarif_beslenme_beslenme_id_fkey FOREIGN KEY (beslenme_id) REFERENCES public.beslenme_turu(beslenme_id);

ALTER TABLE ONLY public.tarif_beslenme
    ADD CONSTRAINT tarif_beslenme_tarif_id_fkey FOREIGN KEY (tarif_id) REFERENCES public.tarif(tarif_id);

ALTER TABLE ONLY public.tarif
    ADD CONSTRAINT tarif_kategori_id_fkey FOREIGN KEY (kategori_id) REFERENCES public.tarif_kategorisi(kategori_id);

ALTER TABLE ONLY public.tarif_kaynak
    ADD CONSTRAINT tarif_kaynak_tarif_id_fkey FOREIGN KEY (tarif_id) REFERENCES public.tarif(tarif_id) ON DELETE CASCADE;

ALTER TABLE ONLY public.tarif_malzeme
    ADD CONSTRAINT tarif_malzeme_malzeme_id_fkey FOREIGN KEY (malzeme_id) REFERENCES public.malzeme(malzeme_id);

ALTER TABLE ONLY public.tarif_malzeme
    ADD CONSTRAINT tarif_malzeme_tarif_id_fkey FOREIGN KEY (tarif_id) REFERENCES public.tarif(tarif_id);

ALTER TABLE ONLY public.tarif
    ADD CONSTRAINT tarif_mutfak_id_fkey FOREIGN KEY (mutfak_id) REFERENCES public.mutfak(mutfak_id);

ALTER TABLE ONLY public.uye
    ADD CONSTRAINT uye_kullanici_id_fkey FOREIGN KEY (kullanici_id) REFERENCES public.kullanici(kullanici_id);

ALTER TABLE ONLY public.yonetici
    ADD CONSTRAINT yonetici_kullanici_id_fkey FOREIGN KEY (kullanici_id) REFERENCES public.kullanici(kullanici_id);

ALTER TABLE ONLY public.yorum
    ADD CONSTRAINT yorum_blog_id_fkey FOREIGN KEY (blog_id) REFERENCES public.blog(blog_id);

ALTER TABLE ONLY public.yorum
    ADD CONSTRAINT yorum_kullanici_id_fkey FOREIGN KEY (kullanici_id) REFERENCES public.kullanici(kullanici_id);


--

COMMIT;
