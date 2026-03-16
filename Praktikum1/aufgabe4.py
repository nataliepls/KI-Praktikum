import cv2
import matplotlib.pyplot as plt

# 4.1: Bild einlesen
bild = cv2.imread('Praktikum1/example.jpg')

# WICHTIG: OpenCV liest standardmäßig in BGR (Blau, Grün, Rot).
# Für eine korrekte Anzeige brauchen wir RGB (Rot, Grün, Blau).
bild_rgb = cv2.cvtColor(bild, cv2.COLOR_BGR2RGB)

# 4.2: Bild zuschneiden (Cropping)
# Ein Bild ist ein Array: bild[y_start:y_end, x_start:x_end]
# Wir schneiden hier einen Bereich aus 
zugeschnitten = bild_rgb[50:400, 100:500]

# 4.3: Bild skalieren (Resizing)
# Zielgröße: 200x200 Pixel
ziel_groesse = (200, 200)
skaliert = cv2.resize(zugeschnitten, ziel_groesse)

# Ergebnisse anzeigen
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(zugeschnitten)
plt.title("Zugschnitten (Originalfarben)")

plt.subplot(1, 2, 2)
plt.imshow(skaliert)
plt.title("Skaliert auf 200x200")

plt.show()