import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# EXTRACT
df = pd.read_csv('BMW sales data (2010-2024).csv')
#print('Righe e colonne:', df.shape)
#print(df.head())
#print(df.info())

# TRANSFORM

# Rimuovo le righe duplicate
df.drop_duplicates(inplace=True)

# Rimuovo le righe con valori mancanti/vuoti
df.dropna(inplace=True)

# Stampo la forma del dataset dopo la pulizia per verificare
#print('Dopo pulizia:', df.shape)

# Normalizzo il testo: rimuovo spazi extra nelle colonne str
df['Model'] = df['Model'].str.strip()
df['Region'] = df['Region'].str.strip()
df['Color'] = df['Color'].str.strip()
df['Fuel_Type'] = df['Fuel_Type'].str.strip()
df['Transmission'] = df['Transmission'].str.strip()
df['Sales_Classification'] = df['Sales_Classification'].str.strip()

#print('Testo normalizzato')

# Correggo i tipi di dati delle coonne numeriche 
df['Year'] = df['Year'].astype(int)
df['Price_USD'] = df['Price_USD'].astype(float)
df['Sales_Volume'] = df['Sales_Volume'].astype(int)
df['Mileage_KM'] = df['Mileage_KM'].astype(int)
df['Engine_Size_L'] = df['Engine_Size_L'].astype(float)

#print('Tipi corretti')
#print(df.dtypes)

# Creo nuove colonne
df['Revenue_USD'] = df['Price_USD'] * df['Sales_Volume']
df['Decade'] = df['Year'].apply(lambda y: '2010s' if y < 2020 else '2020s')

#print('Colonne nuove create')
#print(df[['Year', 'Price_USD', 'Sales_Volume', 'Revenue_USD', 'Decade']].head())

# Rimuovo righe con valori anomali
df = df[(df["Price_USD"] > 0) & (df["Sales_Volume"] > 0)]

#print("Dopo filtro anomalie:", df.shape)

# LOAD
# creo tabella
os.makedirs('output', exist_ok=True)
# salvo df pulito come csv
df.to_csv('output/bmw_cleaned.csv', index=False)

#print('CSV pulito salvato')

# AGGREGAZIONI
#Per il Bar Chart: sommo le vendite per ogni modello
sales_by_model = (
    df.groupby('Model')['Sales_Volume']
    .sum()
    .reset_index()
    .sort_values('Sales_Volume', ascending=False)
)
# Per il Line Chart: sommo le vendite per ogni anno
sales_by_year = (
    df.groupby('Year')['Sales_Volume']
    .sum()
    .reset_index()
)
# Per la Heatmap: sommo le vendite per ogni combinazione
heatmap_data = (
    df.groupby(['Region', 'Model'])['Sales_Volume']
    .sum()
    .unstack(fill_value=0)
)

#print('Aggregazioni pronte')

# VISUALIZZAZIONI
# Imposto lo stile generale di tutti i grafici
sns.set_theme(style='darkgrid', palette='muted')

# Grafico 1: Bar Chart - Modelli piu venduti
# figsize=(12,6) = larghezza 12, altezza 6 in pollici
fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(
    data=sales_by_model.head(10),
    x='Model',
    y='Sales_Volume',
    palette='Blues_d',
    ax=ax
)

# Titolo e etichette assi
ax.set_title('Top 10 Modelli BMW per Vendite Totali', fontsize=16, fontweight='bold')
ax.set_xlabel('Modello')
ax.set_ylabel('Volume di Vendite')

# Ruoto le etichette sull' asse X di 30 gradi per leggibilità
ax.tick_params(axis='x', rotation=30)
plt.tight_layout() # aggiusta i margini
plt.savefig('output/01_bar_modelli_venduti.png', dpi=150) # salvo come immagine
plt.show() # mostra nel grafico
#print('Bar chart salvato')

# Grafico 2: Line Chart - Vendite per anno
fig, ax = plt.subplots(figsize=(12, 5))
sns.lineplot(
    data=sales_by_year,
    x='Year',
    y='Sales_Volume',
    marker='o',
    color='steelblue',
    linewidth=2.5,
    ax=ax
)

ax.set_title('Vendite BMW per Anno (2010-2024)', fontsize=16,fontweight='bold')
ax.set_xlabel('Anno')
ax.set_ylabel('Volume di Vendite')

# Forza gli anni sull' asse x ad essere interi
ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True))

plt.tight_layout()
plt.savefig('output/02_line_vendite_anno.png', dpi=150)
plt.show()
#print('Line chart salvato')

# Grafico 3: Heatmap - Regione x Modello
fig,ax = plt.subplots(figsize=(14,6))

sns.heatmap(
    heatmap_data, 
    annot=True, # scrive i numeri dentro ogni cella
    fmt=',d', # formato numero con separatore migliaia
    cmap='YlOrRd', # colori dal giallo - arancione - rosso
    linewidths=0.5, # sottile linea tra celle
    ax=ax
)

ax.set_title("Vendite per Regione e Modello", fontsize=16, fontweight="bold")
ax.set_xlabel("Modello")
ax.set_ylabel("Regione")
plt.xticks(rotation=30, ha="right")  # ruoto etichette asse X

plt.tight_layout()
plt.savefig("output/03_heatmap_regione_modello.png", dpi=150)
plt.show()
#print("Heatmap salvata ")

# Grafico 4: Scatter Plot - Prezzo vs Chilometraggio
fig, ax = plt.subplots(figsize=(10, 6))

sns.scatterplot(
    data=df.sample(n=2000, random_state=42),   # uso solo 200 righe casuali
                                            # per non sovraffolare il grafico
                                            # random_state=42 rende riproducibile
    x='Mileage_KM', # asse x = chilometraggio
    y='Price_USD', # asse y = prezzo
    hue='Fuel_Type', # colore diverso per ogni tipo di carburante
    alpha=0.6,
    s=50,
    ax=ax
)

ax.set_title("Prezzo vs Chilometraggio per Tipo di Carburante", fontsize=16, fontweight="bold")
ax.set_xlabel("Chilometraggio (KM)")
ax.set_ylabel("Prezzo (USD)")

plt.tight_layout()
plt.savefig("output/04_scatter_prezzo_km.png", dpi=150)
plt.show()
#print("Scatter plot salvato ✅")

print("\n🏁 Analisi BMW completata! Grafici salvati nella cartella output/")

