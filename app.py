import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore


# WCZYTANIE DANYCH

df = pd.read_csv("mieszkania_warszawa.csv")

print("=" * 50)
print("WSTĘPNA EKSPLORACJA DANYCH")
print("=" * 50)

print("\nSHAPE")
print(df.shape)

print("\nINFO")
print(df.info())

print("\nDESCRIBE")
print(df.describe())

print("\nBRAKI DANYCH")
print(df.isnull().sum())

print("""
Wnioski z eksploracji:

- brak brakujących danych,
- występują bardzo wysokie ceny mieszkań,
- maksymalny metraż jest nienaturalnie duży,
- rok budowy zawiera błędne wartości,
- dane zawierają sztucznie dodane outliery.
""")


# STATYSTYKI OPISOWE


print("\n" + "=" * 50)
print("STATYSTYKI OPISOWE")
print("=" * 50)

print(f"Średnia cena: {df['cena_pln'].mean():,.2f} PLN")
print(f"Mediana ceny: {df['cena_pln'].median():,.2f} PLN")
print(f"Odchylenie standardowe: {df['cena_pln'].std():,.2f}")

skew = df["cena_pln"].skew()
kurt = df["cena_pln"].kurt()

print(f"Skośność (Skewness): {skew:.2f}")
print(f"Kurtoza (Kurtosis): {kurt:.2f}")

if skew > 0:
    print("Rozkład cen jest prawostronnie skośny.")
else:
    print("Rozkład cen nie jest prawostronnie skośny.")


# METRAŻ

q1 = df["metraz_m2"].quantile(0.25)
q3 = df["metraz_m2"].quantile(0.75)
iqr = q3 - q1

print("\nSTATYSTYKI METRAŻU")

print(f"Q1: {q1:.2f}")
print(f"Q3: {q3:.2f}")
print(f"IQR: {iqr:.2f}")


# DZIELNICE


print("\nLICZBA DZIELNIC")

print(df["dzielnica"].nunique())

print("\nLICZBA OFERT W DZIELNICACH")

print(df["dzielnica"].value_counts())


# CENA ZA METR KWADRATOWY


df["cena_pln_per_m2"] = (
        df["cena_pln"] /
        df["metraz_m2"]
)

print("\nDODANO KOLUMNĘ: cena_pln_per_m2")

print(df.head())

# ANALIZA POJEDYNCZYCH ZMIENNYCH


print("\n" + "=" * 50)
print("ANALIZA POJEDYNCZYCH ZMIENNYCH")
print("=" * 50)


# HISTOGRAM CEN


plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="cena_pln",
    bins=40,
    kde=True
)

plt.title("Histogram cen mieszkań")
plt.xlabel("Cena [PLN]")
plt.ylabel("Liczba ofert")

plt.tight_layout()
plt.show()

print("""
Histogram cen pokazuje wyraźną prawostronną skośność.
Większość mieszkań ma ceny z niższego zakresu,
natomiast występują pojedyncze bardzo drogie oferty.
""")


# HISTOGRAM METRAŻU


plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="metraz_m2",
    bins=35,
    kde=True,
    color="orange"
)

plt.title("Histogram metrażu mieszkań")
plt.xlabel("Metraż [m²]")
plt.ylabel("Liczba ofert")

plt.tight_layout()
plt.show()

print("""
Najwięcej mieszkań ma powierzchnię około 40–70 m².
Widoczne są pojedyncze bardzo duże metraże.
""")


# BOXPLOT CEN


plt.figure(figsize=(12, 4))

sns.boxplot(
    data=df,
    x="cena_pln"
)

plt.title("Boxplot cen mieszkań")

plt.tight_layout()
plt.show()

print("""
Boxplot pokazuje liczne wartości odstające.
Są to bardzo drogie mieszkania lub celowo dodane outliery.
""")


# COUNTPLOT DZIELNIC


plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    y="dzielnica",
    order=df["dzielnica"].value_counts().index
)

plt.title("Liczba ofert według dzielnic")
plt.xlabel("Liczba ofert")
plt.ylabel("Dzielnica")

plt.tight_layout()
plt.show()


# ANALIZA ZALEŻNOŚCI


print("\n" + "=" * 50)
print("ANALIZA ZALEŻNOŚCI")
print("=" * 50)

df_corr = df.copy()

df_corr["ma_balkon"] = df_corr["ma_balkon"].astype(int)
df_corr["ma_miejsce_parkingowe"] = (
    df_corr["ma_miejsce_parkingowe"]
    .astype(int)
)

corr = (
    df_corr
    .select_dtypes(include="number")
    .corr()
)

plt.figure(figsize=(12, 8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Macierz korelacji")

plt.tight_layout()
plt.show()

print("\nKorelacje z ceną mieszkania:\n")

print(
    corr["cena_pln"]
    .sort_values(ascending=False)
)


# SCATTER PLOT


plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x="metraz_m2",
    y="cena_pln",
    hue="dzielnica",
    alpha=0.7
)

plt.title("Metraż a cena mieszkania")

plt.tight_layout()
plt.show()


# CENA ZA M²


plt.figure(figsize=(14, 6))

sns.boxplot(
    data=df,
    x="dzielnica",
    y="cena_pln_per_m2"
)

plt.xticks(rotation=45)

plt.title("Cena za m² według dzielnic")

plt.tight_layout()
plt.show()

print("\nŚrednia cena za m²:")

print(
    df.groupby("dzielnica")["cena_pln_per_m2"]
    .mean()
    .sort_values(ascending=False)
)

print("""
Najdroższe dzielnice pod względem ceny za m²
to zazwyczaj Śródmieście oraz Wilanów.
""")

# DETEKCJA OUTLIERÓW


print("\n" + "=" * 50)
print("DETEKCJA OUTLIERÓW")
print("=" * 50)


# IQR - CENA


q1 = df["cena_pln"].quantile(0.25)
q3 = df["cena_pln"].quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers_iqr = df[
    (df["cena_pln"] < lower) |
    (df["cena_pln"] > upper)
    ]

print(f"\nOutliery (IQR): {len(outliers_iqr)}")


# Z-SCORE


df["z_score"] = np.abs(
    zscore(df["cena_pln"])
)

outliers_z = df[
    df["z_score"] > 3
    ]

print(f"Outliery (Z-score): {len(outliers_z)}")


# MODIFIED Z-SCORE


median = df["cena_pln"].median()

mad = np.median(
    np.abs(df["cena_pln"] - median)
)

modified_z = (
        0.6745 *
        (df["cena_pln"] - median)
        / mad
)

df["modified_z"] = np.abs(modified_z)

outliers_modified = df[
    df["modified_z"] > 3.5
    ]

print(
    f"Outliery (Modified Z-score): "
    f"{len(outliers_modified)}"
)


# OUTLIERY METRAŻU


q1_area = df["metraz_m2"].quantile(0.25)
q3_area = df["metraz_m2"].quantile(0.75)

iqr_area = q3_area - q1_area

lower_area = q1_area - 1.5 * iqr_area
upper_area = q3_area + 1.5 * iqr_area

outliers_area = df[
    (df["metraz_m2"] < lower_area) |
    (df["metraz_m2"] > upper_area)
    ]

print("\nTOP 5 największych metraży:\n")

print(
    outliers_area[
        [
            "id_oferty",
            "metraz_m2",
            "cena_pln"
        ]
    ]
    .sort_values(
        by="metraz_m2",
        ascending=False
    )
    .head()
)


# BŁĘDNE LATA BUDOWY


wrong_years = df[
    (df["rok_budowy"] < 1900) |
    (df["rok_budowy"] > 2026)
    ]

print("\nNiepoprawne lata budowy:\n")

print(
    wrong_years[
        [
            "id_oferty",
            "rok_budowy",
            "dzielnica"
        ]
    ]
)

print(
    f"\nLiczba błędnych rekordów: "
    f"{len(wrong_years)}"
)


# PODSUMOWANIE


print("\n===== PODSUMOWANIE =====")

print(f"IQR: {len(outliers_iqr)} outlierów")
print(f"Z-score: {len(outliers_z)} outlierów")
print(f"Modified Z-score: {len(outliers_modified)} outlierów")

print("""
Wnioski:

• Wszystkie trzy metody wykrywają wartości odstające,
  jednak każda z nich jest bardziej lub mniej czuła.

• Modified Z-score jest bardziej odporny
  na ekstremalne wartości.

• W danych znajdują się również
  błędne lata budowy oraz nienaturalnie
  duże metraże mieszkań.
""")

# CZYSZCZENIE DANYCH


print("\n" + "=" * 50)
print("CZYSZCZENIE DANYCH")
print("=" * 50)

# Usunięcie błędnych lat budowy

df_clean = df[
    (df["rok_budowy"] >= 1900)
    &
    (df["rok_budowy"] <= 2026)
    ].copy()

print(
    f"Liczba rekordów po usunięciu błędnych lat: "
    f"{len(df_clean)}"
)


# WINSORYZACJA


lower_cap = df_clean["cena_pln"].quantile(0.01)
upper_cap = df_clean["cena_pln"].quantile(0.99)

df_clean["cena_pln_capped"] = df_clean["cena_pln"].clip(
    lower=lower_cap,
    upper=upper_cap
)

print("\nDodano kolumnę: cena_pln_capped")


# LOGARYTMOWANIE

df_clean["cena_pln_log"] = np.log1p(
    df_clean["cena_pln"]
)

print("\nSkewness przed logarytmowaniem:")

print(
    round(
        df_clean["cena_pln"].skew(),
        4
    )
)

print("\nSkewness po logarytmowaniu:")

print(
    round(
        df_clean["cena_pln_log"].skew(),
        4
    )
)


# PORÓWNANIE HISTOGRAMÓW

fig, ax = plt.subplots(
    1,
    2,
    figsize=(14, 5)
)

sns.histplot(
    df_clean["cena_pln"],
    bins=40,
    kde=True,
    ax=ax[0]
)

ax[0].set_title(
    "Cena przed logarytmowaniem"
)

ax[0].set_xlabel("Cena")

sns.histplot(
    df_clean["cena_pln_log"],
    bins=40,
    kde=True,
    ax=ax[1]
)

ax[1].set_title(
    "Cena po logarytmowaniu"
)

ax[1].set_xlabel("log(Cena)")

plt.tight_layout()

plt.show()


# ZAPIS OCZYSZCZONYCH DANYCH


df_clean.to_csv(
    "mieszkania_warszawa_clean.csv",
    index=False
)

print("\nZapisano plik:")
print("mieszkania_warszawa_clean.csv")


# WNIOSKI


print("\n" + "=" * 50)
print("WNIOSKI")
print("=" * 50)

print("""

1. Rozkład cen mieszkań jest wyraźnie
   prawostronnie skośny.

2. Największy wpływ na cenę mieszkania
   ma metraż oraz cena za metr kwadratowy.

3. Najwyższe ceny za m² osiągają
   mieszkania w Śródmieściu
   oraz Wilanowie.

4. W danych wykryto wartości odstające,
   takie jak bardzo wysokie ceny,
   ogromne metraże oraz błędne lata budowy.

5. Zastosowanie winsoryzacji
   oraz logarytmowania zmniejszyło
   wpływ wartości odstających
   i poprawiło rozkład danych.

""")

print("=" * 50)
print("ANALIZA ZAKOŃCZONA")
print("=" * 50)