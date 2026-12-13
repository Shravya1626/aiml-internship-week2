# AIML Internship: Week 2 (Data Cleaning, EDA, Feature Engineering)

**Intern:** Shravya R, SDM Technologies
**Dataset:** [Titanic: Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic/data) (Kaggle), `train.csv`

## What this project does

| Notebook | Task |
|----------|------|
| `notebooks/04_data_cleaning.ipynb` | Handle missing values, outliers and encoding, with a documented cleaning log |
| `notebooks/05_eda.ipynb` | 6 visualisations, each with the question it answers and a written insight |
| `notebooks/06_feature_engineering.ipynb` | 7 new features, with their impact measured by cross-validation |

## Project structure

```
aiml-internship-week2/
├── data/            train.csv (download from Kaggle), titanic_cleaned.csv, titanic_features.csv
├── notebooks/       04, 05 and 06
├── outputs/         cleaning_log.csv, feature_impact.csv
├── figures/         EDA charts and feature charts (PNG)
├── requirements.txt
└── README.md
```

## How to run

```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
jupyter notebook
```

1. Download `train.csv` from Kaggle and put it in the `data/` folder.
2. Run the notebooks **in order**: 04, then 05, then 06 (each uses the file saved by the one before).

## Cleaning steps in short

- **Missing values:** `Age` filled with the median of the Pclass+Sex group, `Embarked` with the mode, `Cabin` turned into a `HasCabin` flag and dropped.
- **Outliers:** IQR rule used to inspect; ages kept (valid), `Fare` capped at the 99th percentile.
- **Encoding:** `Sex` to `Sex_male`, `Embarked` one-hot encoded, `Pclass` kept ordinal.

## Feature engineering in short

`FamilySize`, `IsAlone`, `Title`, `IsChild`, `TicketGroupSize`, `FarePerPerson`, `Age_x_Class`.
Impact is measured with a Random Forest and repeated 5-fold cross-validation (see `outputs/feature_impact.csv`).

## Results

Measured with a Random Forest and 5-fold cross-validation repeated 3 times:

- Baseline accuracy: 81.5% (+/- 1.7)
- Best single feature: `FarePerPerson` (+0.75 points), followed by `Title` (+0.52 points)
- All 7 new features together: 81.9% (+0.38 points)
- The gains are smaller than the fold-to-fold noise (about 1.7 to 2.3 points), so none of the new features is a clear improvement on this dataset. The baseline already holds most of the useful signal.

## What I learned

- Check the data first, and explain every cleaning decision.
- Charts need a question and a written insight.
- Every new feature must be tested against a baseline.
