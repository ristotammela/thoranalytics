# thoranalytics
Cleansing THOR Vietnam air war dataset, feature extraction and data analytics.

[![Quality gate](https://sonarcloud.io/api/project_badges/quality_gate?project=ristotammela_thoranalytics)](https://sonarcloud.io/summary/new_code?id=ristotammela_thoranalytics)


# Prerequisites

## Python environment

Create and activate a virtual environment from the repository root in PowerShell:

```powershell
python -m venv .venv --prompt THOR
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

When finished, deactivate the virtual environment with:

```powershell
deactivate
```



## DuckDB command-line tool

Install the DuckDB CLI with Windows Package Manager (`winget`) in PowerShell:

```powershell
winget install --id DuckDB.cli --exact
```

Open a new PowerShell window, then verify the installation:

```powershell
duckdb --version
```

You can start DuckDB notebook in-browser editor by:

```powershell
duckdb -ui 
```

With the Python environment activated and the DuckDB CLI installed, you can do
complete build by running:

```powershell
.\thor-build.ps1
```



## Updating the Power BI Parquet path

If you move or clone the repository to a different location, update the Power BI
`PathParquet` parameter to point to this repository's
`data/processed/THOR_Analysis.parquet`:

```powershell
python .\scripts\update_pbi_parquet_path.py
```



## Running Jupyter notebooks

Jupyter notebooks contain data analytics and are stored in [notebooks](notebooks/).
In Visual Studio Code, open the repository root as the workspace. The workspace
settings set the notebook working directory to `notebooks/`; paths from notebooks
to processed data and model files therefore use `../data/processed/` and `../model/`.

# Dataflow

Data manipulation is carried out by DuckDB.
Data analytics are carried done in Jupyter and exported as joblibs.
Data visualizations in PowerBI.
Excel can be used for random spreadsheet modeling.






## Geocoding

Original data is improved with better country identifying data.

## Converting a source CSV to Parquet

Pass explicit paths to the conversion helper so it works independently of the
machine or current working directory:

```powershell
python .\scripts\makeparquet.py `
    --input .\data\raw\THOR_Vietnam_Bombing_Operations.csv `
    --output .\data\raw\THOR_Vietnam_Bombing_Operations.parquet
```


```mermaid
flowchart LR
 
    raw>"data/raw/THOR_Vietnam_Bombing_Operations.parquet"]
    geocoder["/scripts/reverse_geocode.py"]
    geocoded>"data/processed/THOR_Vietnam_Bombing_Operations_geocoded.parquet"]
    

 
    raw --> geocoder
    geocoder --> geocoded
    
   
```

This step can be executed by
```powershell
python .\scripts\reverse_geocode.py
```


## Generating more user friendly data

Data is extracted from previous step and appended with additional columns
from csv-files. 


```mermaid
flowchart LR

    geocoded>"data/processed/THOR_Vietnam_Bombing_Operations_geocoded.parquet"]
    weapons>"data/raw/THOR_Vietnam_Weapons_Glossary.csv"]
    aircraft>"data/raw/THOR_Vietnam_Aircraft_Glossary.csv"]
    database[("DuckDB")]
    parquet>"data/processed/THOR_Analysis.parquet"]
    etlscript["/scripts/thor_etl.sql"]
    click etlscript href "./sql/thor_etl.sql" "Open ETL SQL"


    subgraph datasources["Extraction"]
        geocoded>"data/processed/THOR_Vietnam_Bombing_Operations_geocoded.parquet"]
        weapons>"data/raw/THOR_Vietnam_Weapons_Glossary.csv"]
        aircraft>"data/raw/THOR_Vietnam_Aircraft_Glossary.csv"]

    end

    subgraph trasformations["Transformation"]
        etlscript["/scripts/thor_etl.sql"]
    end

    subgraph load["Load"]
        parquet
    end

  
    geocoded --> database
    weapons --> database
    aircraft --> database
    etlscript --> database
    database --> parquet
  
   
```

This step can be executed with

```powershell
Get-Content .\sql\thor_etl.sql | duckdb
```


## Model building loop

Model building is an iterative loop where model results are written back to
Thor_Analysis.parquet and iterated again.

```mermaid
flowchart LR


    joblibmodel["joblib-model"]
    output>data/processed/THOR_Analysis.parquet]
    powerbi["Power BI"]
    spreadsheet["Excel spreadsheet"]
    duckdbnotebook["DuckDB notebook"]
    jupyter["Jupyter generates models"]
    modelupdate[("Duckdb")]
    load["/scripts/predict_hochiminhtrail"]

    
   subgraph modeling["Model building loop"]
        jupyter["Jupyter generates models"]
        joblibmodel["joblib-model"]
        modelupdate[("Duckdb")]
        load["/scripts/predict_hochiminhtrail"]
       
    end

    subgraph analytics["additional analytics"]
        powerbi["Power BI"]
        spreadsheet["Excel spreadsheet"]
        duckdbnotebook["DuckDB notebook"]
     
    end

  
    output --> powerbi
    output --> spreadsheet
    output --> jupyter
    output --> duckdbnotebook

    jupyter --> joblibmodel
    joblibmodel --> modelupdate
    modelupdate --> output
    load --> modelupdate
    
  
    
```

Run Notebook and it generates a joblib-file to directory [Model](model/) 


Generated joblib model generates csv-files with following command.


```powershell
python .\scripts\predict_hochiminhtrail.py
```

Generated file is in directory [predictions](predictions/) and can be uploaded
to database by following command.


```powershell
Get-Content .\sql\thor_modelupdate.sql | duckdb
```










