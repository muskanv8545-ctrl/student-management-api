from fastapi import FastAPI

app = FastAPI(
    title = "student management api",
    description= "A rest api to manage student records",
    version="1.0.0"
)
@app.get("/")
def home():
    return {
        "message":"student management api is running!"
    }