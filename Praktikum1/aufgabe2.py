import pandas as pd
#Aufgabe 2.1: Schreiben Sie ein Programm, das den Datensatz mit Hilfe von pandas einließt.
mais = pd.read_csv('Praktikum1\crop_yield.csv')

#Aufgabe 2.2: Verwenden Sie die pandas „Bordmittel“, um Informationen über den Datensatz herauszufinden.
print("Aufgabe 2.2 Infos über meine maistastischen Daten (Spaltennamen und Datentypen)")

mais.info()

#2.2 
print("Wie viele Datensample gibt es?")
print(len(mais)) 

#2.2
print("Was sind die minimal und Maximalwerte je Spalte?")
print(mais.describe().loc[['min', 'max']])


# 2.3 Erweitern Sie ihr Script und erzeugen Sie einen gefilterten Datensatz, der nur Werte 
# beinhaltet an denen mehr als 100mm Regen gefallen ist und ein Ertrag von über 7 ton/ha erreicht wurde.
# Wir nutzen die Boolean Indexierung direkt auf deiner 'mais'-Variable
gefilterter_mais = mais[(mais['Rainfall_mm'] > 100) & (mais['Yield_tons_per_hectare'] > 7)]

print("\n--- Aufgabe 2.3: Gefilterter Datensatz ---")
print(f"Anzahl der Zeilen nach der Filterung: {len(gefilterter_mais)}")
print(gefilterter_mais.head(10)) #hier kann jede Zahl stehen, wenn man keine Zahl angibt ist 5 standard 

