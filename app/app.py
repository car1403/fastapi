from app.model.board import Board
# from app.api.db import *
import app.api.db as db

from fastapi import FastAPI

app = FastAPI(title="Board API")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/board/get/{id}")
def board_get(id: str):
    """ 특정 ID로 Board 한건 조회 """
    try:
        result = db.get_board(id)
    except:
        return {"status_code": 405, "msg":"입력시 오류 발생"}
    return result

@app.get("/board/getall")
def board_getall():
    """ Board 전체 조회 """
    # [{},{}]
    result = db.list_boards()
    return result

@app.post("/board/create")
def board_create(board: Board):
    """ Board 신규 등록  """
    result = db.create_board(board.title, board.content)
    return result

@app.delete("/board/delete/{id}")
def board_delete(id: str):
    """ Board 삭제  """
    try:
        result = db.delete_board(id)
    except:
        return {"status_code": 406, "msg": "삭제 시 오류"}
    return result

@app.put("/board/update/{id}")
def board_update(id: str, board: Board):
    """ Board 수정  """
    try:
        result = db.update_board(id, board.title, board.content)
    except: 
        return {"status_code": 406, "msg": "수정 시 오류"}
    return result
