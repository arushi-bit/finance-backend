from fastapi import FastAPI
from routes import users, records, dashboard

app = FastAPI(title="Finance Backend")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(records.router, prefix="/records", tags=["Records"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])

@app.get("/")
def root():
    return {"message": "Finance Backend Running"}
