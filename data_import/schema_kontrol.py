from db_connection import baglanti_kur

baglanti = baglanti_kur()
baglanti.set_session(readonly=True)

cursor = baglanti.cursor()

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

print("\nFONKSIYON BILGILERI")
print("-" * 60)

for fonksiyon in fonksiyonlar:
    print("Fonksiyon:", fonksiyon[0])
    print("Parametreler:", fonksiyon[1])
    print("Donus tipi:", fonksiyon[2])
    print("-" * 60)

print("Toplam fonksiyon sayisi:", len(fonksiyonlar))

# Triggerlari getir
cursor.execute("""
    SELECT
        tablo.relname,
        t.tgname,
        pg_get_triggerdef(t.oid),
        t.tgenabled
    FROM pg_trigger t
    JOIN pg_class tablo
        ON t.tgrelid = tablo.oid
    JOIN pg_namespace sema
        ON tablo.relnamespace = sema.oid
    WHERE sema.nspname = 'public'
    AND NOT t.tgisinternal
    ORDER BY tablo.relname, t.tgname;
""")

triggerlar = cursor.fetchall()

print("\nTRIGGER BILGILERI")
print("-" * 60)

for trigger in triggerlar:
    print("Tablo:", trigger[0])
    print("Trigger adi:", trigger[1])
    print("Tanim:", trigger[2])
    print("Durum:", trigger[3])
    print("-" * 60)

print("Toplam trigger sayisi:", len(triggerlar))

cursor.close()
baglanti.close()