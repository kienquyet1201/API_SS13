from schema import CeateBooksItem,ResponsecreateBook,GetAllBook,ResponseBooksItem,ResponsecupdateBook,UpdateBooksItem
from fastapi import FastAPI,HTTPException,status,Depends
from database import engine,Base,library_db
from sqlalchemy.orm import Session
import model
import book_service

app=FastAPI()
Base.metadata.create_all(bind=engine)
@app.get("/", status_code=status.HTTP_200_OK)
def check_server():
    return {"message": "API đang chạy ổn định!"}
@app.post("/books",status_code=status.HTTP_201_CREATED,response_model=ResponsecreateBook)
def add_books(new_book:CeateBooksItem,db:Session=Depends(library_db)):
    new_book_db=book_service.handle_create_books(db=db,new_book=new_book)
    return {
        "message":"thêm sách thành công",
        "data":new_book_db
    }
@app.get("/books",status_code=status.HTTP_200_OK,response_model=GetAllBook)
def get_book_db(db:Session=Depends(library_db)):
    list_book_db=book_service.handle_get_books(db=db)
    return{
        "message":"lấy dữ liệu thành công",
        "data":list_book_db
    }
@app.get("/books/{book_id}",status_code=status.HTTP_200_OK,response_model=ResponseBooksItem)
def get_book_item_db(book_id:int,db:Session=Depends(library_db)):
    book=book_service.handle_get_books_item(db=db,book_id=book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Không tìm thấy sách")
    return book
@app.put("/books/{book_id}",status_code=status.HTTP_200_OK,response_model=ResponsecupdateBook)
def update_books(book_id:int,update_book:UpdateBooksItem,db:Session=Depends(library_db)):
    update_book_db=book_service.handle_update_books(db=db,update_book=update_book,book_id=book_id)
    if not update_book_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Không tìm thấy sách")
    return {
        "message":"cập nhật sách thành công",
        "data":update_book_db
    }
@app.delete("/books/{book_id}",status_code=status.HTTP_200_OK)
def delete_books(book_id:int,db:Session=Depends(library_db)):
    delete_books_db=book_service.handle_delete_books(db=db,book_id=book_id)
    if not delete_books_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Không tìm thấy sách")
    return {
        "message":"xoá sách thành công",
    }