from uuid import UUID

from fastapi import FastAPI

app = FastAPI(title="Board API")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/board/get/{id}")
def board_get(id: str):
    """ 특정 ID로 Board 한건 조회 """
    return {"status":id}

@app.get("/board/getall")
def board_getall():
    """ Board 전체 조회 """
    return {"status":"ok"}

@app.get("/board/create")
def board_create():
    """ Board 신규 등록  """
    return {"status":"ok"}
