import pandas as pd
import unicodedata
import re

ARCHIVO_MATRIZ = 'LISTA-MATRIZ-OBSERVADOS-OBRA-2026.xlsx'
ARCHIVO_NEGRA = 'lista-negra-obra-2026-05-07.xlsx'
ARCHIVO_SALIDA = 'resultado_comparativa.xlsx'


def normalizar(texto):
    """Mayúsculas, sin tildes, sin signos, espacios simples."""
    if pd.isna(texto):
        return ""
    s = unicodedata.normalize('NFKD', str(texto))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.upper()
    s = re.sub(r'[^A-ZÑ\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def clave_canonica(texto):
    """Tokens ordenados alfabéticamente — insensible al orden de apellidos/nombres."""
    tokens = normalizar(texto).split()
    return ' '.join(sorted(tokens))


# 1. Cargar
df_matriz = pd.read_excel(ARCHIVO_MATRIZ)
df_negra = pd.read_excel(ARCHIVO_NEGRA)

# 2. Construir nombre completo en lista-negra
df_negra['NOMBRE_COMPLETO'] = (
    df_negra['Apellido Paterno'].fillna('').astype(str) + ' ' +
    df_negra['Apellido Materno'].fillna('').astype(str) + ' ' +
    df_negra['Nombres'].fillna('').astype(str)
)

# 3. Claves canónicas (tokens ordenados)
df_matriz['CLAVE'] = df_matriz['TRABAJADOR'].apply(clave_canonica)
df_negra['CLAVE'] = df_negra['NOMBRE_COMPLETO'].apply(clave_canonica)

claves_matriz = set(df_matriz['CLAVE']) - {''}
claves_negra = set(df_negra['CLAVE']) - {''}

# 4. Conjuntos
en_ambas = claves_matriz & claves_negra
solo_negra = claves_negra - claves_matriz
solo_matriz = claves_matriz - claves_negra

# 5. Filtrar filas originales
coincidencias = df_negra[df_negra['CLAVE'].isin(en_ambas)].drop(columns=['CLAVE'])
df_solo_negra = df_negra[df_negra['CLAVE'].isin(solo_negra)].drop(columns=['CLAVE'])
df_solo_matriz = df_matriz[df_matriz['CLAVE'].isin(solo_matriz)].drop(columns=['CLAVE'])

# 6. Resumen
print(f"Matriz observados : {len(df_matriz)} registros ({len(claves_matriz)} únicos)")
print(f"Lista negra       : {len(df_negra)} registros ({len(claves_negra)} únicos)")
print(f"Coincidencias     : {len(en_ambas)}")
print(f"Solo en lista neg.: {len(solo_negra)}")
print(f"Solo en matriz    : {len(solo_matriz)}")

# 7. Guardar
with pd.ExcelWriter(ARCHIVO_SALIDA, engine='openpyxl') as writer:
    coincidencias.to_excel(writer, sheet_name='Coincidencias', index=False)
    df_solo_negra.to_excel(writer, sheet_name='Solo_Lista_Negra', index=False)
    df_solo_matriz.to_excel(writer, sheet_name='Solo_Matriz', index=False)

print(f"\nGenerado: {ARCHIVO_SALIDA}")
