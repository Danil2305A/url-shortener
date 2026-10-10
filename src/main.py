import uvicorn
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Hello, World!"}


def main() -> None:
    uvicorn.run(app, reload=True)


if __name__ == "__main__":
    main()
