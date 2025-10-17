from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="Square API", version="1.0.0")


class SquareResponse(BaseModel):
    squared: float


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/square/{number}", response_model=SquareResponse)
def compute_square(number: float):
    return {"squared": number * number}


if __name__ == "__main__":
    # For local development convenience
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


