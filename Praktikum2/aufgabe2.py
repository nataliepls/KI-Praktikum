import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.ensemble import IsolationForest

# --- Aufgabe 2.1: Datensatz erzeugen ---
# Erzeuge 300 Samples in 2 Clustern 
X, _ = make_blobs(n_samples=300, centers=2, random_state=42, cluster_std=1.0)

# Erzeuge 10 zusätzliche zufällige Ausreißer mit numpy 
# Wir wählen einen Bereich, der außerhalb der normalen Cluster liegt
outliers = np.random.uniform(low=-10, high=10, size=(10, 2))

# Füge die Ausreißer den ursprünglichen Daten hinzu 
X_combined = np.vstack([X, outliers])

# --- Aufgabe 2.2: Visualisierung der Daten ---
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.scatter(X_combined[:, 0], X_combined[:, 1], c='gray', s=20, label='Datenpunkte')
plt.title("Aufgabe 2.2: Rohdaten mit Outliern")
plt.legend()

# --- Aufgabe 2.3: Outlier Detection mit Isolation Forest ---
# Initialisiere den Algorithmus 
# 'contamination' gibt an, welchen Anteil an Outliern wir erwarten (ca. 10/310 ≈ 0.03)
iso_forest = IsolationForest(contamination=0.03, random_state=42)

# Finde die Ausreißer (1 = Inlier, -1 = Outlier)
y_pred = iso_forest.fit_predict(X_combined)

# Visualisierung der Ergebnisse 
plt.subplot(1, 2, 2)
# Inlier in Blau, Outlier in Rot darstellen
plt.scatter(X_combined[y_pred == 1, 0], X_combined[y_pred == 1, 1], c='blue', s=20, label='Normal')
plt.scatter(X_combined[y_pred == -1, 0], X_combined[y_pred == -1, 1], c='red', s=40, edgecolors='black', label='Outlier')
plt.title("Aufgabe 2.3: Erkannte Outlier")
plt.legend()

plt.tight_layout()
plt.show()