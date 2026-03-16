import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Datensatz wieder laden
df = pd.read_csv('Praktikum1\crop_yield.csv') 

# 2. Datensatz um den Faktor 1000 reduzieren (Aufgabe 3.1)
# frac=0.001 bedeutet, dass wir nur 0,1% der Daten behalten
df_sampled = df.sample(frac=0.001) 

# 3. Scatterplot erstellen
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df_sampled, x='Rainfall_mm', y='Yield_tons_per_hectare') 

# 4. Beschriftung hinzufügen
plt.title("Aufgabe 3.1: Zusammenhang Rainfall vs. Yield (Sample 1:1000)")
plt.xlabel("Niederschlagsmenge (mm)")
plt.ylabel("Ertrag (ton/ha)")

# 5. Grafik anzeigen
plt.show()


# Aufgabe 3.2: Scatterplot mit 'hue' (Farbkodierung)
plt.figure(figsize=(10, 6))

# Wir setzen 'hue' auf 'Crop_Type', um die Fruchtarten farblich zu trennen
sns.scatterplot(data=df_sampled, x='Rainfall_mm', y='Yield_tons_per_hectare', hue='Crop')

# Titel und Beschriftung
plt.title("Aufgabe 3.2: Rainfall vs. Yield (nach Fruchtart)")
plt.xlabel("Niederschlag (mm)")
plt.ylabel("Ertrag (ton/ha)")

# Legende außerhalb des Plots platzieren, falls sie zu groß ist
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.show()