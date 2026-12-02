## Dataset
I used a dataset found on Kaggle (https://www.kaggle.com/datasets/eliasdabbas/web-server-access-logs?select=access.log). It's a dataset from an Iranian ecommerce website.

## Execution order
1) etl.ipynb
This file cleans and structures data. It also imports functions from logic.py file, which implement custom logic to create new column. At the end, database used for further analysis is created.
2) eda_analysis.ipynb


## How to run Streamlit app