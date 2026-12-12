
from psycopg2 import sql
from db_connection import baglanti_kur
from api_rollback_test import test_host


baglanti = baglanti_kur()

try:

    # Veritabaninda degisiklik yapilmasini engelle
    baglanti.set_session(
        readonly=True,
        autocommit=False
    )

    if baglanti.info.host == test_host:

        raise ValueError(
            "Test veritabanina baglanildi."
        )

    with baglanti.cursor() as cursor:

        print("\nBAGLANTI KONTROLU")
        print("=" * 60)

        cursor.execute("""
            SELECT current_database(),
                   current_user,
                   current_schema();
        """)

        veritabani, kullanici, sema = cursor.fetchone()

        print("Veritabani:", veritabani)
        print("Kullanici:", kullanici)
        print("Sema:", sema)

        if veritabani != "saglikli_yasam":

            raise ValueError("Yanlis veritabani.")

        cursor.execute("SHOW transaction_read_only;")

        if cursor.fetchone()[0] != "on":

            raise ValueError("Salt okunur mod aktif degil.")

        print("Salt okunur mod: AKTIF")

        # Tablolari getir
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_type = 'BASE TABLE'
            ORDER BY table_name;
        """)

        tablolar = [
            satir[0] for satir in cursor.fetchall()
        ]

        print("\nTABLOLAR VE KAYIT SAYILARI")
        print("=" * 60)

        for tablo in tablolar:

            sorgu = sql.SQL(
                "SELECT COUNT(*) FROM public.{}"
            ).format(sql.Identifier(tablo))

            cursor.execute(sorgu)

            print(tablo, ":", cursor.fetchone()[0])

        print("\nToplam tablo:", len(tablolar))

        # Fonksiyonlari getir
        cursor.execute("""
            SELECT
                p.proname,
                pg_get_function_identity_arguments(p.oid),
                pg_get_function_result(p.oid)
            FROM pg_proc p
            JOIN pg_namespace n
                ON p.pronamespace = n.oid
            WHERE n.nspname = 'public'
              AND p.prokind = 'f'
            ORDER BY p.proname;
        """)

        fonksiyonlar = cursor.fetchall()

        normal_fonksiyonlar = []
        trigger_fonksiyonlari = []

        for fonksiyon in fonksiyonlar:

            if fonksiyon[2] == "trigger":

                trigger_fonksiyonlari.append(fonksiyon)

            else:

                normal_fonksiyonlar.append(fonksiyon)

        print("\nNORMAL SQL FONKSIYONLARI")
        print("=" * 60)

        for ad, parametre, donus in normal_fonksiyonlar:

            print(ad + "(" + parametre + ")")
            print("Donus tipi:", donus)

        print(
            "Toplam normal fonksiyon:",
            len(normal_fonksiyonlar)
        )

        print("\nTRIGGER FONKSIYONLARI")
        print("=" * 60)

        for ad, parametre, donus in trigger_fonksiyonlari:

            print(ad)

        print(
            "Toplam trigger fonksiyonu:",
            len(trigger_fonksiyonlari)
        )

        # Tablolara bagli triggerlari getir
        cursor.execute("""
            SELECT
                c.relname,
                t.tgname,
                t.tgenabled,
                pg_get_triggerdef(t.oid)
            FROM pg_trigger t
            JOIN pg_class c
                ON t.tgrelid = c.oid
            JOIN pg_namespace n
                ON c.relnamespace = n.oid
            WHERE n.nspname = 'public'
              AND NOT t.tgisinternal
            ORDER BY c.relname, t.tgname;
        """)

        triggerlar = cursor.fetchall()

        print("\nTRIGGERLAR")
        print("=" * 60)

        for tablo, ad, durum, tanim in triggerlar:

            print("Tablo:", tablo)
            print("Trigger:", ad)
            print("Durum kodu:", durum)
            print("Tanim:", tanim)
            print("-" * 40)

        print("\nToplam trigger:", len(triggerlar))

finally:

    baglanti.rollback()
    baglanti.close()

    print("\nBaglanti kapatildi.")
    print("Veritabaninda degisiklik yapilmadi.")
