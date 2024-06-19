# App Controller:

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import Service.app_service as Service

app = FastAPI()

class CounterClass(BaseModel):
    complete_daytime: bool

@app.post("/datetime/")
async def get_time(date_with_daytime: CounterClass):
    return Service.add_count(date_with_daytime.complete_daytime)   

@app.get("/counter/")
async def get_calls_counter():
    return Service.get_last_count()

if __name__ == "__main__":
    uvicorn.run(app, port=8000, host="0.0.0.0")