from fastapi import FastAPI, HTTPException
import pandas as pd

# create object
app = FastAPI()

# membuat endpoint -> get data dari halaman utama (response: "hello'")
@app.get('/')
def getDataHome():
    """function yang akan memproses request dari get /"""

    return{
        "message": "hello"
    }

@app.get('/data')
def getDataCsv():
    """getting data from csv file"""

    df = pd.read_csv('indonesia_umkm_ecommerce_consumer_behavior_enriched_2026.csv')
    df = df.head(10)

    return {
        "data": df.to_dict(orient='records')
    }

@app.get('/data/{trx_id}') # endpoint untuk get data by trx id
def getDataByTrxId(trx_id: str):
    df = pd.read_csv('indonesia_umkm_ecommerce_consumer_behavior_enriched_2026.csv')

    # filter dataframe by trx_id
    # result = df[(df['transaksi_id'] == trx_id)]
    result = df.query(f"transaksi_id == '{trx_id}'")

    # if result empty -> return/raise error HTTP Exception
    if result.empty:
        raise HTTPException(status_code=404, detail="data not found!")

    return {
        "data": result.to_dict(orient='records')
    }



