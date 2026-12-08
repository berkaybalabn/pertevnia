"""Supabase, public şemasındaki tabloları kendi REST API'siyle dışarı açar.

RLS'yi politikasız açmak bu yolu tamamen kapatır. Django tabloların sahibi olarak
bağlandığı için etkilenmez. Her migrate sonrası çalışır; yeni tablolar da kapsanır.
"""
from django.db import connections


def enable_rls(using="default", **kwargs):
    connection = connections[using]
    if connection.vendor != "postgresql":
        return
    with connection.cursor() as cursor:
        cursor.execute("SELECT tablename FROM pg_tables WHERE schemaname = 'public' AND NOT rowsecurity")
        for (table,) in cursor.fetchall():
            cursor.execute(f"ALTER TABLE public.{connection.ops.quote_name(table)} ENABLE ROW LEVEL SECURITY")
