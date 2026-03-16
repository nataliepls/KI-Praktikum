import pandas as pd
import numpy as np

# 1. Daten einladen (Semikolon als Trenner beachten)
df = pd.read_csv('animal_data_dirty.csv', sep=';')

# 2. Nahezu leere Zeilen entfernen
# Wir löschen Zeilen, die in den Kernspalten (Tier, Land, Gewicht) keine Daten haben
df = df.dropna(subset=['Animal type'], how='all')

# 3. Textbereinigung (Typen & Länder)
# Vereinheitlichung durch Dictionary-Mapping
type_mapping = {
    'European bisson': 'European bison',
    'European bison™': 'European bison',
    'European buster': 'European bison', 
    'red squirel': 'red squirrel',
    'red squirrell': 'red squirrel',
    'wedgehod': 'hedgehog',
    'ledgehod': 'hedgehog',
    'lynx?': 'lynx'
}
df['Animal type'] = df['Animal type'].replace(type_mapping)

country_mapping = {
    'PL': 'Poland',
    'HU': 'Hungary',
    'Hungry': 'Hungary',
    'CZ': 'Czech Republic',
    'Czech': 'Czech Republic',
    'DE': 'Germany'
}
df['Country'] = df['Country'].replace(country_mapping)

# 4. Numerische Fehler korrigieren
# Negative Längen in positive umwandeln (Absolutwert)
df['Body Length cm'] = df['Body Length cm'].abs()

# 5. Datum vereinheitlichen
# Pandas erkennt meist beide Formate automatisch
df['Observation date'] = pd.to_datetime(df['Observation date'], errors='coerce')

# 6. Fehlende Werte behandeln (Beispiel: Gender)
df['Gender'] = df['Gender'].fillna('not determined')

# 7. Bereinigten Datensatz speichern
df.to_csv('animal_data_cleaned.csv', index=False, sep=';')

print("Bereinigung abgeschlossen. Verbleibende Zeilen:", len(df))