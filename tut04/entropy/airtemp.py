import os
from typing import TypedDict

import httpx
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

http = httpx.Client(
    base_url="https://api-open.data.gov.sg",
    headers={"X-Api-Key": os.getenv("DATA_GOV_SG")},
)


class RequestParams(TypedDict):
    date: str
    paginationToken: str


def airtemp(**kwargs: RequestParams):
    resp = http.get("/v2/real-time/api/air-temperature", params=kwargs)
    resp.raise_for_status()
    return resp.json()


def iter_resp():
    resp = airtemp(date="2025-09-01")
    while True:
        for reading in resp["data"]["readings"]:
            yield {
                "timestamp": reading["timestamp"],
                **{r["stationId"]: r["value"] for r in reading["data"]},
            }
        token = resp["data"].get("paginationToken")
        if not token:
            break
        resp = airtemp(date="2025-09-01", paginationToken=token)


df = pd.DataFrame(iter_resp())
df = df.set_index("timestamp").sort_index()
df.index = pd.to_datetime(df.index)
df.to_csv("airtemp.csv")
