# 🏙️ Analiza rynku mieszkań w Warszawie

## 📜 Opis projektu

Projekt został wykonany w języku **Python** w ramach przedmiotu **Zarządzanie Big Data**.

Celem projektu była pełna eksploracyjna analiza danych dotyczących ofert sprzedaży mieszkań w Warszawie.

Analiza obejmuje:

- 📥 wczytanie danych z pliku CSV,
- 📊 statystyki opisowe,
- 📈 wizualizację danych,
- 🔍 analizę zależności między zmiennymi,
- 🚨 wykrywanie wartości odstających (outlierów),
- 🧹 czyszczenie danych,
- 📉 logarytmowanie oraz winsoryzację danych.

---

# 🏗️ Struktura projektu

🗂️ `app.py` – główny program wykonujący analizę danych.

🗂️ `mieszkania_warszawa.csv` – wygenerowany zbiór danych.

🗂️ `mieszkania_warszawa_clean.csv` – oczyszczony zbiór danych po analizie.

---

# 📊 Zakres analizy

Projekt realizuje następujące etapy:

## 📌 Wstępna eksploracja danych

- shape
- info
- describe
- isnull()

---

## 📌 Statystyki opisowe

Obliczono:

- średnią
- medianę
- odchylenie standardowe
- skośność (Skewness)
- kurtozę (Kurtosis)
- kwartyle (Q1, Q3)
- IQR

---

## 📌 Analiza pojedynczych zmiennych

Wykonano:

- 📊 histogram cen mieszkań
- 📊 histogram metrażu
- 📦 boxplot cen
- 📍 countplot liczby ofert według dzielnic

---

## 📌 Analiza zależności

Wykonano:

- 🔥 heatmapę korelacji
- 📈 scatter plot metraż vs cena
- 🏙️ boxplot ceny za m² według dzielnic

---

## 📌 Detekcja outlierów

Zastosowano trzy metody:

- ✅ IQR
- ✅ Z-Score
- ✅ Modified Z-Score

Dodatkowo wykryto:

- nienaturalnie duże metraże,
- błędne lata budowy.

---

## 📌 Czyszczenie danych

Wykonano:

- usunięcie błędnych rekordów,
- winsoryzację,
- logarytmowanie ceny,
- zapis oczyszczonego zbioru.

---

# 🛠️ Wykorzystane biblioteki

🐍 Python

📦 pandas

📦 numpy

📦 matplotlib

📦 seaborn

📦 scipy

---

# 📷 Wyniki analizy

## 📊 Histogram cen mieszkań


![](images/Obraz1.png)

---

## 📊 Histogram metrażu



![](images/Obraz2.png)

---

## 📦 Boxplot cen



![](images/Obraz3.png)

---

## 📍 Liczba ofert według dzielnic



![](images/Obraz4.png)

---

## 🔥 Macierz korelacji



![](images/Obraz5.png)

---

## 📈 Metraż vs cena



![](images/Obraz6.png)

---

## 🏙️ Cena za m² według dzielnic



![](images/Obraz7.png)

---

## 📉 Rozkład cen po logarytmowaniu



![](images/Obraz8.png)

---

# 📌 Najważniejsze wnioski

✅ Rozkład cen mieszkań jest wyraźnie prawostronnie skośny.

✅ Największy wpływ na cenę mieszkania ma jego metraż.

✅ Najdroższe mieszkania za m² znajdują się głównie w Śródmieściu oraz Wilanowie.

✅ W danych wykryto liczne wartości odstające oraz błędne lata budowy.

✅ Zastosowanie winsoryzacji i logarytmowania znacząco poprawiło jakość danych.

---

# 🚀 Jak uruchomić projekt

Zainstaluj wymagane biblioteki:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

Uruchom program:

```bash
python app.py
```

---

# 👨‍💻 Autor

**Cyprian**
