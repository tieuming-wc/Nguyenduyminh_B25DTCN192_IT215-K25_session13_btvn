from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from model import MenuItem
from service import MenuItemBase, MenuItemUpdate
from datetime import datetime

Base.metadata.create_all(bind=engine)
app = FastAPI()

def standard_response(status_code, message, error, data, path):
    return {
        "statusCode": status_code, "message": message, "error": error,
        "data": data, "path": path, "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    }

@app.post("/menu-items")
def create_item(item: MenuItemBase, db: Session = Depends(get_db)):
    try:
        new_item = MenuItem(**item.model_dump())
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return standard_response(201, "Thêm món ăn thành công", None, new_item, "/menu-items")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
