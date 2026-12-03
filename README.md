# ALX Data Analytics: Maji Ndogo projects

These are the integrated projects I completed in the ALX Data Analytics Programme (with ExploreAI). They all use the same dataset: a survey of 5,654 farm fields in Maji Ndogo, a fictional country, stored in a SQLite database, plus messages sent by five weather stations.

Over the three parts the work goes from exploring the data in Pandas, to checking whether it can be trusted, to turning the cleaning steps into a reusable, tested pipeline.

| Folder | What it covers | Tools |
|---|---|---|
| [P1-pandas-farm-survey](P1-pandas-farm-survey) | Loading the database, fixing data errors, analysing crops, soil and climate | Pandas, SQLAlchemy |
| [P2-eda-data-validation](P2-eda-data-validation) | Exploratory analysis, then checking the survey against the weather station data | Pandas, Seaborn, regex |
| [P3-data-pipeline](P3-data-pipeline) | Python modules for the pipeline, pytest validation and t-tests | Python classes, logging, pytest, SciPy |

## Running it

```
git clone https://github.com/ChaseKelvin/alx-data-analytics.git
cd alx-data-analytics
pip install -r requirements.txt
```

Then open a notebook in P1 or P2, or go into P3 and run `python run_pipeline.py`. Each folder has its own copy of the database, so the notebooks run from inside their folder. P2 and P3 also download the weather station files from ExploreAI's public data repository.

## About me

Kelvin Asiedu Yirenkyi, MSc student in Water Resources Engineering and Management at KNUST, Kumasi.
kerenkyi11@gmail.com

Data: ExploreAI / ALX Africa, Maji Ndogo dataset (fictional).
