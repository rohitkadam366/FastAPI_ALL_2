from fastapi import FastAPI,Depends,status,HTTPException,Response
from pydantic import BaseModel
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from models import Blog
import schema,models
from typing import List


app=FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/blog",status_code=status.HTTP_201_CREATED)
def create(request:schema.Blog, db:Session = Depends(get_db)):
    db_blog = models.Blog(name = request.name , city = request.city)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return request


@app.get("/blog/")
def get_data(db:Session=Depends(get_db)):
    data_get = db.query(models.Blog).all()
    return data_get

@app.get('/blog/{id}',status_code = 200)
def read_data(id:int, db:Session=Depends(get_db)):
    blog= db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"Blog with the {id} is NNOt avainlabe")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'details':f"Blog with the {id} is NNOt avainlabe"}  
    return blog



# | Method                  | Example                                         | Type      | Performance | Memory          | Use Case                           |
# | ----------------------- | ----------------------------------------------- | --------- | ----------- | --------------- | ---------------------------------- |
# | 1️⃣ Object-based delete | `db.delete(blog)`                               | ORM-level | ⚙️ Slower   | 🧠 Loads object | Small deletes, need full ORM logic |
# | 2️⃣ Query-based delete  | `.query(...).delete(synchronize_session=False)` | SQL-level | ⚡ Fast      | 🧠 Doesn’t load | Bulk deletes or simple conditions  |

# @app.delete("/blog/{id}")  # @app.delete("/blog/{id}",status_code = status.HTTP_204_NO_CONTENT)  ---> then not use return 'data' only use return
# def delete_blog(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog {id} not found")

#     db.delete(blog)
#     db.commit()
#     return {"message": f"Blog {id} deleted successfully"}


@app.delete("/blog/{id}",status_code = status.HTTP_204_NO_CONTENT)
def delete_blog(id:int,db:Session = Depends(get_db)):
    delete_blog = db.query(models.Blog).filter(models.Blog.id == id).delete(synchronize_session=False)
    if not delete_blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"Blog id {id} deleted ")
    db.commit()
    return 

