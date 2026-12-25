from fastapi import FastAPI

from routes import router

app=FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "from your AI engineer"}

app.include_router(router)
