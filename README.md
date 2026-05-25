# BMW Sales Analysis — Python, Pandas & Seaborn

Analisi esplorativa delle vendite BMW dal 2010 al 2024 su un dataset di 50.000 record, 
sviluppata con Python, Pandas e Seaborn.

## Descrizione

Questo progetto implementa un'analisi completa EDA (Exploratory Data Analysis) che:
- **Estrae** i dati da un dataset CSV con 50.000 record di vendite BMW
- **Trasforma** i dati pulendo duplicati, valori mancanti e anomalie
- **Visualizza** i risultati con 4 grafici professionali

## Tecnologie utilizzate

- Python 3
- Pandas
- Seaborn
- Matplotlib

## Trasformazioni applicate

- Rimozione duplicati e valori mancanti
- Normalizzazione testo (strip spazi)
- Correzione tipi di dati
- Creazione colonna `Revenue_USD` (Price × Sales_Volume)
- Creazione colonna `Decade` (2010s / 2020s)
- Filtro valori anomali

## Visualizzazioni

| Grafico | Descrizione |
|---------|-------------|
| `01_bar_modelli_venduti.png` | Top 10 modelli BMW per vendite totali |
| `02_line_vendite_anno.png` | Andamento vendite per anno (2010-2024) |
| `03_heatmap_regione_modello.png` | Vendite per regione e modello |
| `04_scatter_prezzo_km.png` | Prezzo vs Chilometraggio per tipo carburante |

## Insight principali

- La **7 Series** è il modello più venduto in assoluto
- Il **2022** è stato l'anno con il picco massimo di vendite
- **Asia** e **Europe** sono le regioni con i volumi più alti
- Non esiste correlazione evidente tra chilometraggio e prezzo

## File

| File | Descrizione |
|------|-------------|
| `bmw_sales_analysis.py` | Script principale |
| `BMW_sales_data_(2010-2024).csv` | Dataset originale |
| `output/bmw_cleaned.csv` | Dataset pulito |
| `output/01_bar_modelli_venduti.png` | Grafico 1 |
| `output/02_line_vendite_anno.png` | Grafico 2 |
| `output/03_heatmap_regione_modello.png` | Grafico 3 |
| `output/04_scatter_prezzo_km.png` | Grafico 4 |

## Come eseguire

```bash
pip install pandas seaborn matplotlib
python bmw_sales_analysis.py
```

## Dataset

Dataset pubblico disponibile su Kaggle:
[BMW Sales Data 2010-2024](https://www.kaggle.com)
