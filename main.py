import uvicorn
import fastapi

app = fastapi.FastAPI(title="Api de inventario")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)