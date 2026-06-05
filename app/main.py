from fastapi import FastAPI


app = FastAPI(title="CRUD FastAPI Project")


@app.get("/")
def root():
    return {"message": "FastAPI CRUD project"}
